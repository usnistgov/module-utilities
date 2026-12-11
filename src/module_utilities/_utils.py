from __future__ import annotations

from inspect import getdoc
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .typing import HasDoc


def resolve_docstring(obj: str | HasDoc) -> str:
    """Extract docstring from str or object."""
    return obj if isinstance(obj, str) else (getdoc(obj) or "")
