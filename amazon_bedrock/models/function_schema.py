from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .function import Function, FunctionDict


class FunctionSchema(SdkBaseModel):
    """Exactly one member is set."""

    functions: Optional[list[Function]] = UNSET
    """A list of functions that each define an action in the action group."""


class FunctionSchemaDict(TypedDict):
    functions: NotRequired[list[FunctionDict]]
