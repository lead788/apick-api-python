"""호출 결과 / Call results."""

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True)
class ApickMeta:
    """호출 정보 / Call metadata.

    cost: 사용한 포인트(응답에 있을 때) / points charged, when reported.
    duration_ms: 처리 시간(밀리초, 응답에 있을 때) / processing time in ms, when reported.
    """

    cost: Optional[float] = None
    duration_ms: Optional[float] = None


@dataclass(frozen=True)
class ApickResult:
    """JSON 결과 / JSON result. ``data`` 는 응답의 ``data`` 항목입니다."""

    data: Any
    meta: ApickMeta


@dataclass(frozen=True)
class ApickBinaryResult:
    """파일(바이너리) 결과 / Binary file result (PDF, ZIP, audio, ...)."""

    content: bytes
    content_type: str
    filename: Optional[str]
    meta: ApickMeta

    def save(self, path: str) -> str:
        """내용을 파일로 저장하고 경로를 돌려줍니다 / Write the content to ``path`` and return it."""
        with open(path, "wb") as handle:
            handle.write(self.content)
        return path
