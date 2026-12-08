from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.require_confirmation import RequireConfirmationOrStr
from .parameter_detail_amazon_bedrock_agents_api import (
    ParameterDetailAmazonBedrockAgentsApi,
    ParameterDetailAmazonBedrockAgentsApiDict,
)


class FunctionDefinition(SdkBaseModel):
    name: str
    """A name for the function."""

    description: Optional[str] = UNSET
    """A description of the function and its purpose."""

    parameters: Optional[dict[str, ParameterDetailAmazonBedrockAgentsApi]] = UNSET
    """The parameters that the agent elicits from the user to fulfill the function."""

    require_confirmation: Optional[RequireConfirmationOrStr] = Field(default=UNSET, alias="requireConfirmation")
    """Contains information if user confirmation is required to invoke the function."""


class FunctionDefinitionDict(TypedDict):
    name: str
    description: NotRequired[str]
    parameters: NotRequired[dict[str, ParameterDetailAmazonBedrockAgentsApiDict]]
    require_confirmation: NotRequired[RequireConfirmationOrStr]
