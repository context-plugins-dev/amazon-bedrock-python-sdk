from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_reranking_metadata_selective_mode_configuration import (
    BedrockAgentRerankingMetadataSelectiveModeConfiguration,
    BedrockAgentRerankingMetadataSelectiveModeConfigurationDict,
)
from .enums.selection_mode_amazon_bedrock_flows_api import SelectionModeAmazonBedrockFlowsApiOrStr


class BedrockAgentMetadataConfigurationForReranking(SdkBaseModel):
    selection_mode: SelectionModeAmazonBedrockFlowsApiOrStr = Field(alias="selectionMode")
    """The mode for selecting metadata fields for reranking."""

    selective_mode_configuration: Optional[BedrockAgentRerankingMetadataSelectiveModeConfiguration] = Field(
        default=UNSET, alias="selectiveModeConfiguration"
    )
    """Exactly one member is set."""


class BedrockAgentMetadataConfigurationForRerankingDict(TypedDict):
    selection_mode: SelectionModeAmazonBedrockFlowsApiOrStr
    selective_mode_configuration: NotRequired[BedrockAgentRerankingMetadataSelectiveModeConfigurationDict]
