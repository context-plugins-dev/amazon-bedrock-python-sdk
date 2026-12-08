from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.selection_mode_amazon_bedrock_evaluation_jobs_api import SelectionModeAmazonBedrockEvaluationJobsApiOrStr
from .reranking_metadata_selective_mode_configuration import (
    RerankingMetadataSelectiveModeConfiguration,
    RerankingMetadataSelectiveModeConfigurationDict,
)


class MetadataConfigurationForReranking(SdkBaseModel):
    selection_mode: SelectionModeAmazonBedrockEvaluationJobsApiOrStr = Field(alias="selectionMode")
    """The mode for selecting which metadata fields to include in the reranking process. Valid values are ALL (use all
    available metadata fields) or SELECTIVE (use only specified fields)."""

    selective_mode_configuration: Optional[RerankingMetadataSelectiveModeConfiguration] = Field(
        default=UNSET, alias="selectiveModeConfiguration"
    )
    """Exactly one member is set."""


class MetadataConfigurationForRerankingDict(TypedDict):
    selection_mode: SelectionModeAmazonBedrockEvaluationJobsApiOrStr
    selective_mode_configuration: NotRequired[RerankingMetadataSelectiveModeConfigurationDict]
