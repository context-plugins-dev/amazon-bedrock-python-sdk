from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_field_for_reranking import BedrockAgentFieldForReranking, BedrockAgentFieldForRerankingDict


class BedrockAgentRerankingMetadataSelectiveModeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    fields_to_include: Optional[list[BedrockAgentFieldForReranking]] = Field(default=UNSET, alias="fieldsToInclude")
    """Specifies the metadata fields to include in the reranking process."""

    fields_to_exclude: Optional[list[BedrockAgentFieldForReranking]] = Field(default=UNSET, alias="fieldsToExclude")
    """Specifies the metadata fields to exclude from the reranking process."""


class BedrockAgentRerankingMetadataSelectiveModeConfigurationDict(TypedDict):
    fields_to_include: NotRequired[list[BedrockAgentFieldForRerankingDict]]
    fields_to_exclude: NotRequired[list[BedrockAgentFieldForRerankingDict]]
