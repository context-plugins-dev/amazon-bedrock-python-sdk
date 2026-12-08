from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_bedrock_agents_api import TypeAmazonBedrockAgentsApiOrStr
from .return_control_results import ReturnControlResults, ReturnControlResultsDict


class AgentCollaboratorInputPayload(SdkBaseModel):
    type_: Optional[TypeAmazonBedrockAgentsApiOrStr] = Field(default=UNSET, alias="type")
    """The input type."""

    text: Optional[str] = UNSET
    """Input text."""

    return_control_results: Optional[ReturnControlResults] = Field(default=UNSET, alias="returnControlResults")


class AgentCollaboratorInputPayloadDict(TypedDict):
    type_: NotRequired[TypeAmazonBedrockAgentsApiOrStr]
    text: NotRequired[str]
    return_control_results: NotRequired[ReturnControlResultsDict]
