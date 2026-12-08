from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_reranking_metadata_selective_mode_configuration import (
    BedrockAgentRuntimeRerankingMetadataSelectiveModeConfiguration,
    BedrockAgentRuntimeRerankingMetadataSelectiveModeConfigurationDict,
)
from .enums.selection_mode import SelectionModeOrStr


class BedrockAgentRuntimeMetadataConfigurationForReranking(SdkBaseModel):
    selection_mode: SelectionModeOrStr = Field(alias="selectionMode")
    """Specifies whether to consider all metadata when reranking, or only the metadata that you select. If you specify
    SELECTIVE, include the selectiveModeConfiguration field."""

    selective_mode_configuration: Optional[BedrockAgentRuntimeRerankingMetadataSelectiveModeConfiguration] = Field(
        default=UNSET, alias="selectiveModeConfiguration"
    )
    """Exactly one member is set."""


class BedrockAgentRuntimeMetadataConfigurationForRerankingDict(TypedDict):
    selection_mode: SelectionModeOrStr
    selective_mode_configuration: NotRequired[BedrockAgentRuntimeRerankingMetadataSelectiveModeConfigurationDict]
