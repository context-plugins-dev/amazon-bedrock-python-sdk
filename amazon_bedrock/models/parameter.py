from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Parameter(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the parameter."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the parameter."""

    value: Optional[str] = UNSET
    """The value of the parameter."""


class ParameterDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    value: NotRequired[str]
