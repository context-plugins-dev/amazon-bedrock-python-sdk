from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiParameter(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the parameter."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The data type for the parameter."""

    value: Optional[str] = UNSET
    """The value of the parameter."""


class ApiParameterDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    value: NotRequired[str]
