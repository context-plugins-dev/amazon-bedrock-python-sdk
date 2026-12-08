from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .generated_response_part import GeneratedResponsePart, GeneratedResponsePartDict
from .retrieved_reference import RetrievedReference, RetrievedReferenceDict


class BedrockAgentRuntimeCitation(SdkBaseModel):
    generated_response_part: Optional[GeneratedResponsePart] = Field(default=UNSET, alias="generatedResponsePart")
    retrieved_references: Optional[list[RetrievedReference]] = Field(default=UNSET, alias="retrievedReferences")
    """Contains metadata about the sources cited for the generated response."""


class BedrockAgentRuntimeCitationDict(TypedDict):
    generated_response_part: NotRequired[GeneratedResponsePartDict]
    retrieved_references: NotRequired[list[RetrievedReferenceDict]]
