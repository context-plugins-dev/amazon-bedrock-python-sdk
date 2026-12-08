from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_citation import BedrockAgentRuntimeCitation, BedrockAgentRuntimeCitationDict
from .enums.guardrail_action import GuardrailActionOrStr
from .retrieve_and_generate_output import RetrieveAndGenerateOutput, RetrieveAndGenerateOutputDict


class RetrieveAndGenerateResponse(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session. When you first make a RetrieveAndGenerate request, Amazon Bedrock
    automatically generates this value. You must reuse this value for all subsequent requests in the same conversational
    session. This value allows Amazon Bedrock to maintain context and knowledge from previous interactions. You can't
    explicitly set the sessionId yourself."""

    output: RetrieveAndGenerateOutput
    citations: Optional[list[BedrockAgentRuntimeCitation]] = UNSET
    """A list of segments of the generated response that are based on sources in the knowledge base, alongside
    information about the sources."""

    guardrail_action: Optional[GuardrailActionOrStr] = Field(default=UNSET, alias="guardrailAction")
    """Specifies if there is a guardrail intervention in the response."""


class RetrieveAndGenerateResponseDict(TypedDict):
    session_id: str
    output: RetrieveAndGenerateOutputDict
    citations: NotRequired[list[BedrockAgentRuntimeCitationDict]]
    guardrail_action: NotRequired[GuardrailActionOrStr]
