from typing import Sequence


class NotCoveredError(LookupError):
    """Raised when a name is not covered by this package."""

    def __init__(self, name: str, kind: str, suggestions: Sequence[str]) -> None:
        self.name = name
        self.kind = kind
        self.suggestions = list(suggestions)
        super().__init__(self._build_message())

    def _build_message(self) -> str:
        message = f"'{self.name}' is not a covered {self.kind}."
        if self.suggestions:
            message += " Did you mean: " + ", ".join(self.suggestions) + "?"
        return message
