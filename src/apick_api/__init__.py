"""에이픽(APICK) API Python 클라이언트 / Python client for the APICK API.

>>> from apick_api import ApickClient
>>> client = ApickClient()   # APICK_API_KEY 환경변수 사용
"""

from .client import DEFAULT_BASE_URL, ApickClient
from ._services import SERVICES
from .errors import ApickApiError
from .form import FilePart
from .results import ApickBinaryResult, ApickMeta, ApickResult

__version__ = "1.1.0"
__all__ = [
    "ApickClient",
    "ApickApiError",
    "ApickResult",
    "ApickBinaryResult",
    "ApickMeta",
    "FilePart",
    "SERVICES",
    "DEFAULT_BASE_URL",
    "__version__",
]
