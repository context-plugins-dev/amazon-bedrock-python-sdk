from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_citation import BedrockAgentRuntimeCitation, BedrockAgentRuntimeCitationDict


class Attribution(SdkBaseModel):
    citations: Optional[list[BedrockAgentRuntimeCitation]] = UNSET
    """A list of citations and related information for a part of an agent response."""


class AttributionDict(TypedDict):
    citations: NotRequired[list[BedrockAgentRuntimeCitationDict]]
