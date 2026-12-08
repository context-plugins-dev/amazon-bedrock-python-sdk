from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_result_configuration_bundle import (
    RecommendationResultConfigurationBundle,
    RecommendationResultConfigurationBundleDict,
)
from .tool_description_output import ToolDescriptionOutput, ToolDescriptionOutputDict


class ToolDescriptionRecommendationResult(SdkBaseModel):
    tools: Optional[list[ToolDescriptionOutput]] = UNSET
    """The list of tools with their recommended descriptions."""

    configuration_bundle: Optional[RecommendationResultConfigurationBundle] = Field(
        default=UNSET, alias="configurationBundle"
    )
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code if the recommendation failed."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message if the recommendation failed."""


class ToolDescriptionRecommendationResultDict(TypedDict):
    tools: NotRequired[list[ToolDescriptionOutputDict]]
    configuration_bundle: NotRequired[RecommendationResultConfigurationBundleDict]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
