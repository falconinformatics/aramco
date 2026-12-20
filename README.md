# python

Plain-English explanations of Python built-in functions and standard library
modules, written for students meeting Python for the first time.
Made by Falcon Informatics.

Version 0.0.1 (pre-alpha). No third-party dependencies, no network access,
Python 3.9 or newer.

## Project status

This project is under active development by Falcon Informatics. Version 0.0.1
is the first public release: it deliberately covers a small set of the
built-in functions and standard library modules beginners meet first, so we
can get the format right before growing it.

We plan to cover more built-in functions and more standard library modules in
upcoming releases. Because the API is still pre-alpha, details may change
between early versions. Feedback and suggestions for what to cover next are
welcome through the [issue tracker](https://github.com/falconinformatics/python/issues).

## Install

```
pip install python
```

## Usage

```python
from python import explain, get_explanation, list_functions, library_info, NotCoveredError

explain("len")                      # prints the explanation

data = get_explanation("  RANGE ")  # case and surrounding spaces are ignored
print(data["syntax"])               # range(stop) or range(start, stop, step)

print(list_functions())
# ['dict', 'input', 'int', 'len', 'list', 'print', 'range', 'str']

print(library_info("math"))

try:
    explain("lenn")
except NotCoveredError as error:
    print(error)                    # 'lenn' is not a covered function. Did you mean: len?
```

## What is covered

- Built-in functions: `print`, `len`, `range`, `input`, `int`, `str`, `list`, `dict`
- Standard library modules: `math`, `random`, `os`, `datetime`

## API

| Function | Returns |
|---|---|
| `explain(name)` | `None`; prints the explanation of a built-in function |
| `get_explanation(name)` | `dict` with `name`, `syntax`, `description`, `example`, `common_mistakes` (a list) |
| `list_functions()` | sorted `list` of covered function names |
| `library_info(module)` | `str` with a short overview of a covered module |

Errors:

- `NotCoveredError` (a `LookupError`) for a name that is not covered. Its
  message, and its `suggestions` attribute, list up to 3 close matches.
- `TypeError` when the name is not a string (for example `None` or `42`).
- `ValueError` when the name is empty or only spaces.

## Adding content

All explanations live in `src/python/data.py`. To cover a new function or
module, add an entry to `FUNCTIONS` or `MODULES` there; no code changes are needed.

## Credits

Author: Zabiullah Khan, Syeda Zoya, Juveria Talha, Insiya Maryam, Raju Kumar Allam, Sasi Kumar A

Maintainer: Falcon Informatics

## License

To be decided.
