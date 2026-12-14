"""멀티파트 폼 직렬화 / multipart/form-data serialization.

중첩된 값은 ``a[b][0]`` 형태의 개별 항목으로 보냅니다. 모든 값은 자기 몫의 폼 항목을 가집니다.
Nested values are sent as separate ``a[b][0]``-style form parts.
"""

import os
import uuid
from typing import Any, List, Tuple, Union

_FORBIDDEN = {"__proto__", "prototype", "constructor"}
_MAX_DEPTH = 12


class FilePart:
    """파일 항목 / A file form part."""

    def __init__(self, filename: str, content: bytes, content_type: str = "application/octet-stream") -> None:
        self.filename = filename
        self.content = bytes(content)
        self.content_type = content_type


Field = Tuple[str, Union[str, FilePart]]


def _as_file(value: Any) -> Any:
    if isinstance(value, FilePart):
        return value
    if isinstance(value, (bytes, bytearray)):
        return FilePart("file", bytes(value))
    if isinstance(value, tuple) and 2 <= len(value) <= 3 and isinstance(value[0], str) and isinstance(value[1], (bytes, bytearray)):
        return FilePart(value[0], bytes(value[1]), value[2] if len(value) == 3 else "application/octet-stream")
    if isinstance(value, os.PathLike):
        with open(value, "rb") as handle:
            return FilePart(os.path.basename(os.fspath(value)), handle.read())
    return None


def _text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _type_name(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, (list, tuple)):
        return "array"
    if isinstance(value, dict):
        return "object"
    if isinstance(value, bool):
        return "boolean"
    return "number"


def flatten(payload: Any, endpoint: str = "") -> List[Field]:
    """요청 값을 (이름, 값) 목록으로 펼칩니다 / Flatten a payload into ``(name, value)`` pairs."""
    typed = endpoint == "/rest/json_to_excel"
    fields: List[Field] = []

    def name_of(parts: List[str]) -> str:
        return parts[0] + "".join("[%s]" % key for key in parts[1:])

    def visit(value: Any, parts: List[str]) -> None:
        if len(parts) > _MAX_DEPTH or any(key in _FORBIDDEN or "[" in key or "]" in key for key in parts):
            raise ValueError("Invalid form field path.")
        name = name_of(parts)
        cell = typed and parts[0] == "data_list"
        if value is None and not cell:
            return
        file_part = _as_file(value)
        if file_part is not None:
            fields.append((name, file_part))
            return
        if isinstance(value, (dict, list, tuple)) and len(value) > 0:
            if cell:
                fields.append(("__apick_type" + "".join("[%s]" % key for key in parts), _type_name(value)))
            items = value.items() if isinstance(value, dict) else enumerate(value)
            for key, child in items:
                visit(child, parts + [str(key)])
            return
        if cell and not isinstance(value, str):
            fields.append(("__apick_type" + "".join("[%s]" % key for key in parts), _type_name(value)))
        if not cell and isinstance(value, (dict, list, tuple)):
            return
        fields.append((name, _text(value) if not isinstance(value, (dict, list, tuple)) else ""))

    for key, value in dict(payload or {}).items():
        visit(value, [str(key)])
    return fields


def _quote(text: str) -> str:
    return text.replace("\r", "").replace("\n", "").replace('"', "%22")


def encode_multipart(fields: List[Field]) -> Tuple[bytes, str]:
    """폼 항목을 멀티파트 본문으로 만듭니다 / Encode fields; returns ``(body, content_type)``."""
    boundary = "apick" + uuid.uuid4().hex
    chunks: List[bytes] = []
    for name, value in fields:
        chunks.append(("--%s\r\n" % boundary).encode("ascii"))
        if isinstance(value, FilePart):
            chunks.append(
                (
                    'Content-Disposition: form-data; name="%s"; filename="%s"\r\nContent-Type: %s\r\n\r\n'
                    % (_quote(name), _quote(value.filename), _quote(value.content_type))
                ).encode("utf-8")
            )
            chunks.append(value.content)
        else:
            chunks.append(('Content-Disposition: form-data; name="%s"\r\n\r\n' % _quote(name)).encode("utf-8"))
            chunks.append(str(value).encode("utf-8"))
        chunks.append(b"\r\n")
    chunks.append(("--%s--\r\n" % boundary).encode("ascii"))
    return b"".join(chunks), "multipart/form-data; boundary=" + boundary
