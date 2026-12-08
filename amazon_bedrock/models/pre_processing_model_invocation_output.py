from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_reasoning_content_block import (
    BedrockAgentRuntimeReasoningContentBlock,
    BedrockAgentRuntimeReasoningContentBlockDict,
)
from .metadata import Metadata, MetadataDict
from .pre_processing_parsed_response import PreProcessingParsedResponse, PreProcessingParsedResponseDict
from .raw_response import RawResponse, RawResponseDict


class PreProcessingModelInvocationOutput(SdkBaseModel):
    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The unique identifier of the trace."""

    parsed_response: Optional[PreProcessingParsedResponse] = Field(default=UNSET, alias="parsedResponse")
    raw_response: Optional[RawResponse] = Field(default=UNSET, alias="rawResponse")
    metadata: Optional[Metadata] = UNSET
    reasoning_content: Optional[BedrockAgentRuntimeReasoningContentBlock] = Field(
        default=UNSET, alias="reasoningContent"
    )
    """Exactly one member is set."""


class PreProcessingModelInvocationOutputDict(TypedDict):
    trace_id: NotRequired[str]
    parsed_response: NotRequired[PreProcessingParsedResponseDict]
    raw_response: NotRequired[RawResponseDict]
    metadata: NotRequired[MetadataDict]
    reasoning_content: NotRequired[BedrockAgentRuntimeReasoningContentBlockDict]
