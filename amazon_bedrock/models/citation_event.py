from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_citation import BedrockAgentRuntimeCitation, BedrockAgentRuntimeCitationDict
from .generated_response_part import GeneratedResponsePart, GeneratedResponsePartDict
from .retrieved_reference import RetrievedReference, RetrievedReferenceDict


class CitationEvent(SdkBaseModel):
    citation: Optional[BedrockAgentRuntimeCitation] = UNSET
    generated_response_part: Optional[GeneratedResponsePart] = Field(default=UNSET, alias="generatedResponsePart")
    retrieved_references: Optional[list[RetrievedReference]] = Field(default=UNSET, alias="retrievedReferences")
    """The retrieved references of the citation event."""


class CitationEventDict(TypedDict):
    citation: NotRequired[BedrockAgentRuntimeCitationDict]
    generated_response_part: NotRequired[GeneratedResponsePartDict]
    retrieved_references: NotRequired[list[RetrievedReferenceDict]]
