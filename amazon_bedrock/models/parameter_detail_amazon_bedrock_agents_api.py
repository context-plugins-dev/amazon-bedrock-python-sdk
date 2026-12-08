from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_parameter_detail import TypeParameterDetailOrStr


class ParameterDetailAmazonBedrockAgentsApi(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the parameter. Helps the foundation model determine how to elicit the parameters from the
    user."""

    type_: TypeParameterDetailOrStr = Field(alias="type")
    """The data type of the parameter."""

    required: Optional[bool] = UNSET
    """Whether the parameter is required for the agent to complete the function for action group invocation."""


class ParameterDetailAmazonBedrockAgentsApiDict(TypedDict):
    description: NotRequired[str]
    type_: TypeParameterDetailOrStr
    required: NotRequired[bool]
