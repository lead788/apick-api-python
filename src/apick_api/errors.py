"""에이픽 API 오류 / APICK API errors."""

from typing import Any, Optional


class ApickApiError(Exception):
    """에이픽 호출이 실패했을 때 던지는 오류.

    Raised when an APICK call fails.

    Attributes:
        status: HTTP 상태 코드(네트워크 오류면 0) / HTTP status (0 on network errors).
        code: ``APICK_AUTH_ERROR``, ``APICK_API_ERROR``, ``APICK_TIMEOUT``, ``APICK_NETWORK_ERROR``,
            ``APICK_INVALID_RESPONSE``, ``APICK_PDF_PREPARING`` 중 하나.
        service_code: 서비스가 돌려준 오류 코드(있을 때) / error code returned by the service, if any.
        retry_after: 다시 시도할 때까지의 초(``Retry-After``, 있을 때) / seconds to wait before retrying, if any.
        job_id: 접수된 작업 번호(있을 때) / accepted job id, if any.
    """

    def __init__(
        self,
        message: str,
        *,
        status: int = 0,
        code: str = "APICK_API_ERROR",
        service_code: Optional[str] = None,
        retry_after: Optional[float] = None,
        job_id: Optional[str] = None,
        details: Any = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.service_code = service_code
        self.retry_after = retry_after
        self.job_id = job_id
        self.details = details

    def __repr__(self) -> str:  # pragma: no cover - 표시용
        return "ApickApiError(%r, status=%r, code=%r)" % (str(self), self.status, self.code)
