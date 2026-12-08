from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class ParameterDetail(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the parameter. Helps the foundation model determine how to elicit the parameters from the
    user."""

    type_: TypeOrStr = Field(alias="type")
    """The data type of the parameter."""

    required: Optional[bool] = UNSET
    """Whether the parameter is required for the agent to complete the function for action group invocation."""


class ParameterDetailDict(TypedDict):
    description: NotRequired[str]
    type_: TypeOrStr
    required: NotRequired[bool]
