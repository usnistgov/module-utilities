from __future__ import annotations

from typing import TYPE_CHECKING, cast

import pytest

from module_utilities import cached
from module_utilities._utils import resolve_docstring  # ruff: ignore[import-private-name]

if TYPE_CHECKING:
    from typing import Any


def _dummy() -> None:
    """There"""


@pytest.mark.parametrize(
    ("obj", "expected"),
    [
        ("hello", "hello"),
        (_dummy, "There"),
        (property(cast("Any", _dummy)), "There"),
        (cached.prop(cast("Any", _dummy)), "There"),
        (cached.meth(cast("Any", _dummy)), "There"),
    ],
)
def test_resolve_docstrings(obj: Any, expected: str) -> None:
    assert resolve_docstring(obj) == expected
