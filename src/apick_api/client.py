"""에이픽 API 클라이언트 / APICK API client (standard library only)."""

import json
import os
import re
import socket
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Mapping, Optional, Tuple, Union

from ._services import SERVICES, ServiceMethods
from .errors import ApickApiError
from .form import encode_multipart, flatten
from .results import ApickBinaryResult, ApickMeta, ApickResult

DEFAULT_BASE_URL = "https://apick.app"
DEFAULT_TIMEOUT = 30.0
_USER_AGENT = "apick-api-python"
_PATH = re.compile(r"^/rest/[A-Za-z0-9_\-./]+$")
_LOOPBACK = {"127.0.0.1", "localhost", "::1"}


def _redact(text: Any, api_key: str) -> str:
    out = str(text or "")
    if api_key:
        out = out.replace(api_key, "***")
    out = re.sub(r"(Authorization\s*:\s*Bearer\s*)\S+", r"\1***", out, flags=re.I)
    return re.sub(r"(CL_AUTH_KEY\s*[:=]\s*)\S+", r"\1***", out, flags=re.I)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """리디렉션은 따라가지 않습니다 — 키가 다른 주소로 넘어가지 않게 / never follow redirects."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D401
        return None


def _number(value: Any) -> Optional[float]:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if number == number and number not in (float("inf"), float("-inf")) else None


def _public_error_message(body: Any, fallback: str) -> str:
    if not isinstance(body, dict):
        return fallback
    data = body.get("data") if isinstance(body.get("data"), dict) else {}
    result = body.get("result") if isinstance(body.get("result"), dict) else {}
    for candidate in (data.get("error"), result.get("error"), body.get("error"), body.get("message"), body.get("msg")):
        if isinstance(candidate, str) and candidate.strip():
            return candidate.strip()
    return fallback


def _service_code(body: Any) -> Optional[str]:
    if not isinstance(body, dict):
        return None
    data = body.get("data") if isinstance(body.get("data"), dict) else {}
    code = data.get("code") or data.get("error_code")
    if isinstance(code, str) and code:
        return code
    result = body.get("result") if isinstance(body.get("result"), dict) else {}
    code = result.get("error_code")
    return code if isinstance(code, str) and code else None


def _body_failed(body: Any) -> bool:
    if not isinstance(body, dict):
        return False
    data = body.get("data") if isinstance(body.get("data"), dict) else {}
    result = body.get("result") if isinstance(body.get("result"), dict) else {}
    api = body.get("api") if isinstance(body.get("api"), dict) else {}
    return bool(data.get("error") or result.get("error") or api.get("success") is False)


def _filename(header: Optional[str], fallback: Optional[str]) -> Optional[str]:
    if not isinstance(header, str):
        return fallback
    encoded = re.search(r"filename\*=UTF-8''([^;]+)", header, flags=re.I)
    if encoded:
        try:
            return urllib.parse.unquote(encoded.group(1)).replace("\\", "_").replace("/", "_")
        except Exception:  # pragma: no cover - 대체 해석으로 넘어감
            pass
    plain = re.search(r'filename="?([^";]+)"?', header, flags=re.I)
    return plain.group(1).strip().replace("\\", "_").replace("/", "_") if plain else fallback


class ApickClient(ServiceMethods):
    """에이픽 API 클라이언트.

    APICK API client. 키는 https://apick.app 에서 발급받고, 인자 또는 환경변수 ``APICK_API_KEY`` 로 넘깁니다.

    >>> client = ApickClient()                      # APICK_API_KEY 환경변수 사용
    >>> client.business_details(biz_no="4398700761")
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: Optional[float] = None,
    ) -> None:
        key = (api_key if api_key is not None else os.environ.get("APICK_API_KEY", "")).strip()
        if not key or re.search(r"[\s\x00-\x1f\x7f]", key):
            raise ValueError("APICK API key is required: pass api_key or set APICK_API_KEY.")
        parsed = urllib.parse.urlsplit(base_url)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("base_url must be an http(s) URL.")
        if parsed.scheme == "http" and parsed.hostname not in _LOOPBACK:
            raise ValueError("base_url must use https (plain http is allowed only for loopback tests).")
        if timeout is not None and not timeout > 0:
            raise ValueError("timeout must be a positive number of seconds.")
        self._api_key = key
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._opener = urllib.request.build_opener(_NoRedirect())

    def __repr__(self) -> str:
        return "ApickClient(base_url=%r)" % self._base_url

    # -- 호출 / calls -----------------------------------------------------

    def call(
        self,
        service: str,
        params: Optional[Mapping[str, Any]] = None,
        *,
        idempotency_key: Optional[str] = None,
        timeout: Optional[float] = None,
        **fields: Any,
    ) -> Union[ApickResult, ApickBinaryResult]:
        """이름으로 서비스를 호출합니다 / Call a service by name (see ``SERVICES``).

        요청 값은 ``params`` 딕셔너리나 키워드 인자로 넘기며, 이름은 REST 파라미터 이름 그대로입니다.
        Request values go in ``params`` or keyword arguments, using the REST parameter names.
        """
        definition = SERVICES.get(service)
        if definition is None:
            raise ValueError("Unknown APICK service: %s" % service)
        payload: Dict[str, Any] = dict(params or {})
        payload.update(fields)
        return self._execute(
            definition["method"],
            definition["endpoint"],
            payload,
            send_json=definition["json"],
            output=definition["output"],
            filename=definition["filename"],
            timeout=timeout if timeout is not None else (self._timeout or definition["timeout"]),
            idempotency_key=idempotency_key,
        )

    def request(
        self,
        method: str,
        path: str,
        params: Optional[Mapping[str, Any]] = None,
        *,
        send_json: bool = False,
        output: str = "json",
        timeout: Optional[float] = None,
        idempotency_key: Optional[str] = None,
        **fields: Any,
    ) -> Union[ApickResult, ApickBinaryResult]:
        """``/rest/`` 아래 임의 경로를 호출합니다(작업 번호가 든 경로 등) / Call any ``/rest/`` path, e.g. job status paths."""
        method = method.upper()
        if method not in ("GET", "POST"):
            raise ValueError("method must be GET or POST.")
        if not _PATH.match(path) or ".." in path or "//" in path:
            raise ValueError("path must look like /rest/<name>.")
        if output not in ("json", "binary", "auto"):
            raise ValueError("output must be 'json', 'binary' or 'auto'.")
        payload: Dict[str, Any] = dict(params or {})
        payload.update(fields)
        return self._execute(
            method, path, payload, send_json=send_json, output=output, filename=None,
            timeout=timeout if timeout is not None else (self._timeout or DEFAULT_TIMEOUT),
            idempotency_key=idempotency_key,
        )

    # -- 내부 / internals -------------------------------------------------

    def _execute(
        self,
        method: str,
        endpoint: str,
        payload: Dict[str, Any],
        *,
        send_json: bool,
        output: str,
        filename: Optional[str],
        timeout: float,
        idempotency_key: Optional[str],
    ) -> Union[ApickResult, ApickBinaryResult]:
        headers = {
            "Accept": "*/*" if output in ("binary", "auto") else "application/json",
            "Authorization": "Bearer " + self._api_key,
            "User-Agent": _USER_AGENT,
        }
        if idempotency_key:
            if len(idempotency_key) > 128 or re.search(r"[\r\n]", idempotency_key):
                raise ValueError("idempotency_key must be at most 128 characters.")
            headers["X-Idempotency-Key"] = idempotency_key

        for name in re.findall(r"\{([A-Za-z0-9_]+)\}", endpoint):
            payload = dict(payload)
            value = str(payload.pop(name, ""))
            if not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", value):
                raise ValueError(name + " is required and must be a plain identifier.")
            endpoint = endpoint.replace("{" + name + "}", value)

        url = self._base_url + endpoint
        body: Optional[bytes] = None
        if method == "GET":
            pairs = flatten(payload, endpoint)
            if any(not isinstance(value, str) for _, value in pairs):
                raise ValueError("GET requests cannot carry files.")
            if pairs:
                url += "?" + urllib.parse.urlencode(pairs)
        elif send_json:
            headers["Content-Type"] = "application/json"
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        else:
            body, headers["Content-Type"] = encode_multipart(flatten(payload, endpoint))

        status, response_headers, raw = self._send(method, url, headers, body, timeout)
        return self._finish(status, response_headers, raw, output, filename)

    def _send(self, method: str, url: str, headers: Dict[str, str], body: Optional[bytes], timeout: float) -> Tuple[int, Any, bytes]:
        request = urllib.request.Request(url, data=body, headers=headers, method=method)
        try:
            with self._opener.open(request, timeout=timeout) as response:
                return response.status, response.headers, response.read()
        except urllib.error.HTTPError as error:
            try:
                return error.code, error.headers, error.read()
            finally:
                error.close()
        except (socket.timeout, TimeoutError):
            raise ApickApiError("APICK request timed out after %s s." % timeout, code="APICK_TIMEOUT") from None
        except urllib.error.URLError as error:
            if isinstance(error.reason, (socket.timeout, TimeoutError)):
                raise ApickApiError("APICK request timed out after %s s." % timeout, code="APICK_TIMEOUT") from None
            raise ApickApiError(_redact(error.reason or "APICK network request failed.", self._api_key), code="APICK_NETWORK_ERROR") from None
        except OSError as error:
            raise ApickApiError(_redact(error or "APICK network request failed.", self._api_key), code="APICK_NETWORK_ERROR") from None

    def _finish(self, status: int, headers: Any, raw: bytes, output: str, filename: Optional[str]) -> Union[ApickResult, ApickBinaryResult]:
        content_type = str(headers.get("content-type") or "").lower()
        is_json = "application/json" in content_type or "+json" in content_type
        ok = 200 <= status < 300

        # auto: 파일이면 ApickBinaryResult, JSON 이면 일반 결과 / auto: file -> ApickBinaryResult, JSON -> ApickResult
        if output in ("binary", "auto") and not is_json and ok:
            meta = ApickMeta(cost=_number(headers.get("cost")), duration_ms=_number(headers.get("ms")))
            return ApickBinaryResult(
                content=raw,
                content_type=content_type.split(";")[0] or "application/octet-stream",
                filename=_filename(headers.get("content-disposition"), filename),
                meta=meta,
            )

        try:
            body = json.loads(raw.decode("utf-8", "replace")) if raw else None
        except ValueError:
            raise ApickApiError("APICK returned an unexpected response (HTTP %d)." % status, status=status, code="APICK_INVALID_RESPONSE") from None

        failure = _public_error_message(body, "APICK request failed.")
        failed = _body_failed(body)
        data = body.get("data") if isinstance(body, dict) and isinstance(body.get("data"), dict) else {}
        if output == "binary" and ok and not failed and data.get("pdf") == "preparing":
            job = data.get("job_id")
            raise ApickApiError(
                "APICK has accepted the job but the PDF is not ready yet.",
                status=status, code="APICK_PDF_PREPARING", service_code="REGISTRY_PDF_PREPARING",
                job_id=job if isinstance(job, str) else None,
            )
        if not ok or failed or output == "binary":
            retry = _number(headers.get("retry-after"))
            raise ApickApiError(
                failure,
                status=status,
                code="APICK_AUTH_ERROR" if status == 401 else "APICK_API_ERROR",
                service_code=_service_code(body),
                retry_after=retry if retry and retry > 0 else None,
            )

        api = body.get("api") if isinstance(body, dict) and isinstance(body.get("api"), dict) else {}
        meta = ApickMeta(
            cost=_number(api.get("cost") if api.get("cost") is not None else headers.get("cost")),
            duration_ms=_number(api.get("ms") if api.get("ms") is not None else headers.get("ms")),
        )
        return ApickResult(data=body["data"] if isinstance(body, dict) and "data" in body else body, meta=meta)
