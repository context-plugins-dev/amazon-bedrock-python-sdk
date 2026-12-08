from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_configuration import (
    BedrockDataAutomationConfiguration,
    BedrockDataAutomationConfigurationDict,
)
from .bedrock_foundation_model_configuration import (
    BedrockFoundationModelConfiguration,
    BedrockFoundationModelConfigurationDict,
)
from .enums.parsing_strategy import ParsingStrategyOrStr


class ParsingConfiguration(SdkBaseModel):
    parsing_strategy: ParsingStrategyOrStr = Field(alias="parsingStrategy")
    """The parsing strategy for the data source. For managed knowledge bases, the strategy that you can select depends
    on the embedding model that your knowledge base uses: If your knowledge base uses a native multimodal embedding
    model, specify MULTI_MODAL_EMBEDDINGS. With this strategy, files are sent directly to the embedding model instead of
    being parsed into text. This is the only strategy that is supported for these knowledge bases. Otherwise, specify
    SMART_PARSING. For more information, see Customize ingestion for managed knowledge bases."""

    bedrock_foundation_model_configuration: Optional[BedrockFoundationModelConfiguration] = Field(
        default=UNSET, alias="bedrockFoundationModelConfiguration"
    )
    bedrock_data_automation_configuration: Optional[BedrockDataAutomationConfiguration] = Field(
        default=UNSET, alias="bedrockDataAutomationConfiguration"
    )


class ParsingConfigurationDict(TypedDict):
    parsing_strategy: ParsingStrategyOrStr
    bedrock_foundation_model_configuration: NotRequired[BedrockFoundationModelConfigurationDict]
    bedrock_data_automation_configuration: NotRequired[BedrockDataAutomationConfigurationDict]
