from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_field_for_reranking import (
    BedrockAgentRuntimeFieldForReranking,
    BedrockAgentRuntimeFieldForRerankingDict,
)


class BedrockAgentRuntimeRerankingMetadataSelectiveModeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    fields_to_include: Optional[list[BedrockAgentRuntimeFieldForReranking]] = Field(
        default=UNSET, alias="fieldsToInclude"
    )
    """An array of objects, each of which specifies a metadata field to include in consideration when reranking. The
    remaining metadata fields are ignored."""

    fields_to_exclude: Optional[list[BedrockAgentRuntimeFieldForReranking]] = Field(
        default=UNSET, alias="fieldsToExclude"
    )
    """An array of objects, each of which specifies a metadata field to exclude from consideration when reranking."""


class BedrockAgentRuntimeRerankingMetadataSelectiveModeConfigurationDict(TypedDict):
    fields_to_include: NotRequired[list[BedrockAgentRuntimeFieldForRerankingDict]]
    fields_to_exclude: NotRequired[list[BedrockAgentRuntimeFieldForRerankingDict]]
