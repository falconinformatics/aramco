"""Plain-English explanations of Python built-ins for beginner students."""

from .core import explain, get_explanation, library_info, list_functions
from .errors import NotCoveredError

__all__ = [
    "NotCoveredError",
    "explain",
    "get_explanation",
    "library_info",
    "list_functions",
]

__version__ = "0.0.1"
