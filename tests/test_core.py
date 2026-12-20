import pytest

import python
from python import NotCoveredError, explain, get_explanation, library_info, list_functions

COVERED_FUNCTIONS = ["print", "len", "range", "input", "int", "str", "list", "dict"]
COVERED_MODULES = ["math", "random", "os", "datetime"]
REQUIRED_FIELDS = {"name", "syntax", "description", "example", "common_mistakes"}


def test_public_api_is_exported() -> None:
    assert set(python.__all__) == {
        "explain",
        "get_explanation",
        "list_functions",
        "library_info",
        "NotCoveredError",
    }


def test_list_functions_is_sorted_and_complete() -> None:
    assert list_functions() == sorted(COVERED_FUNCTIONS)


@pytest.mark.parametrize("name", COVERED_FUNCTIONS)
def test_every_function_has_all_fields(name: str) -> None:
    data = get_explanation(name)
    assert set(data) == REQUIRED_FIELDS
    assert data["name"] == name
    for field in ("syntax", "description", "example"):
        assert isinstance(data[field], str) and data[field].strip()
    assert 1 <= len(data["common_mistakes"]) <= 2
    assert all(isinstance(m, str) and m.strip() for m in data["common_mistakes"])


@pytest.mark.parametrize("raw", ["LEN", "  len  ", "\tLen\n"])
def test_lookup_ignores_case_and_whitespace(raw: str) -> None:
    assert get_explanation(raw) == get_explanation("len")


def test_returned_dict_is_a_copy() -> None:
    get_explanation("len")["common_mistakes"].append("changed")
    assert "changed" not in get_explanation("len")["common_mistakes"]


def test_unknown_function_raises_with_suggestions() -> None:
    with pytest.raises(NotCoveredError) as info:
        get_explanation("lenn")
    assert info.value.suggestions == ["len"]
    assert "len" in str(info.value)


def test_suggestions_are_capped_at_three() -> None:
    with pytest.raises(NotCoveredError) as info:
        get_explanation("i")
    assert len(info.value.suggestions) <= 3


def test_unknown_function_without_close_match() -> None:
    with pytest.raises(NotCoveredError) as info:
        get_explanation("zzzzzz")
    assert info.value.suggestions == []
    assert "Did you mean" not in str(info.value)


def test_not_covered_error_is_lookup_error() -> None:
    assert issubclass(NotCoveredError, LookupError)


@pytest.mark.parametrize("bad", [None, 42, 3.5, ["len"], b"len", True])
def test_non_string_input_raises_type_error(bad: object) -> None:
    with pytest.raises(TypeError):
        get_explanation(bad)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        library_info(bad)  # type: ignore[arg-type]


@pytest.mark.parametrize("empty", ["", "   ", "\n\t"])
def test_empty_input_raises_value_error(empty: str) -> None:
    with pytest.raises(ValueError):
        get_explanation(empty)
    with pytest.raises(ValueError):
        library_info(empty)


def test_explain_prints_every_part(capsys: pytest.CaptureFixture[str]) -> None:
    explain("print")
    out = capsys.readouterr().out
    data = get_explanation("print")
    for part in (data["description"], data["syntax"], data["example"], *data["common_mistakes"]):
        assert part in out


def test_explain_unknown_name_raises() -> None:
    with pytest.raises(NotCoveredError):
        explain("prnt")


@pytest.mark.parametrize("module", COVERED_MODULES)
def test_library_info_for_every_module(module: str) -> None:
    info = library_info(f"  {module.upper()} ")
    assert isinstance(info, str)
    assert info.startswith(f"{module}:")


def test_unknown_module_raises_with_suggestions() -> None:
    with pytest.raises(NotCoveredError) as info:
        library_info("maths")
    assert info.value.suggestions == ["math"]
    assert "module" in str(info.value)
