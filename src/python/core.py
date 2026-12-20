import difflib
from typing import Dict, List, Mapping, TypeVar, Union

from .data import FUNCTIONS, MODULES
from .errors import NotCoveredError

T = TypeVar("T")

Explanation = Dict[str, Union[str, List[str]]]

# A cap of 3 keeps the hint readable for a beginner; more options adds noise.
_MAX_SUGGESTIONS = 3


def _normalize(name: object, label: str) -> str:
    if not isinstance(name, str):
        raise TypeError(f"{label} must be a string, not {type(name).__name__}.")
    cleaned = name.strip().lower()
    if not cleaned:
        raise ValueError(f"{label} must not be empty.")
    return cleaned


def _lookup(table: Mapping[str, T], key: str, kind: str) -> T:
    try:
        return table[key]
    except KeyError:
        suggestions = difflib.get_close_matches(key, list(table), n=_MAX_SUGGESTIONS)
        raise NotCoveredError(key, kind, suggestions) from None


def get_explanation(name: str) -> Explanation:
    """Return the explanation of a covered built-in function as a new dict."""
    key = _normalize(name, "name")
    entry = _lookup(FUNCTIONS, key, "function")
    # Copy so callers cannot mutate the shared content table.
    return {
        "name": key,
        "syntax": entry["syntax"],
        "description": entry["description"],
        "example": entry["example"],
        "common_mistakes": list(entry["common_mistakes"]),
    }


def _format_explanation(explanation: Explanation) -> str:
    mistakes = "\n".join(f"  - {item}" for item in explanation["common_mistakes"])
    return (
        f"{explanation['name']}()\n"
        f"Description: {explanation['description']}\n"
        f"Syntax: {explanation['syntax']}\n"
        f"Example:\n{explanation['example']}\n"
        f"Common mistakes:\n{mistakes}"
    )


def explain(name: str) -> None:
    """Print the explanation of a covered built-in function."""
    print(_format_explanation(get_explanation(name)))


def list_functions() -> List[str]:
    """Return the sorted names of all covered built-in functions."""
    return sorted(FUNCTIONS)


def library_info(module: str) -> str:
    """Return a short overview of a covered standard library module."""
    key = _normalize(module, "module")
    return _lookup(MODULES, key, "module")
