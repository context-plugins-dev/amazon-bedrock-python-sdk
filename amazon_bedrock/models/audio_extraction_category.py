from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_extraction_category_type_configuration import (
    AudioExtractionCategoryTypeConfiguration,
    AudioExtractionCategoryTypeConfigurationDict,
)
from .enums.state import StateOrStr
from .enums.type_amazon_bedrock_data_automation_projects_api import TypeAmazonBedrockDataAutomationProjectsApiOrStr


class AudioExtractionCategory(SdkBaseModel):
    state: StateOrStr
    types: Optional[list[TypeAmazonBedrockDataAutomationProjectsApiOrStr]] = UNSET
    type_configuration: Optional[AudioExtractionCategoryTypeConfiguration] = Field(
        default=UNSET, alias="typeConfiguration"
    )


class AudioExtractionCategoryDict(TypedDict):
    state: StateOrStr
    types: NotRequired[list[TypeAmazonBedrockDataAutomationProjectsApiOrStr]]
    type_configuration: NotRequired[AudioExtractionCategoryTypeConfigurationDict]
