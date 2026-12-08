from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_reranking_configuration import (
    AgenticRetrieveRerankingConfiguration,
    AgenticRetrieveRerankingConfigurationDict,
)
from .enums.foundation_model_type import FoundationModelTypeOrStr
from .enums.reranking_model_type_amazon_bedrock_operations_api import RerankingModelTypeAmazonBedrockOperationsApiOrStr
from .foundation_model_configuration import FoundationModelConfiguration, FoundationModelConfigurationDict


class AgenticRetrieveConfiguration(SdkBaseModel):
    foundation_model_type: Optional[FoundationModelTypeOrStr] = Field(default=UNSET, alias="foundationModelType")
    """The type of foundation model to use. CUSTOM uses a specified model, MANAGED uses the service default."""

    foundation_model_configuration: Optional[FoundationModelConfiguration] = Field(
        default=UNSET, alias="foundationModelConfiguration"
    )
    reranking_model_type: Optional[RerankingModelTypeAmazonBedrockOperationsApiOrStr] = Field(
        default=UNSET, alias="rerankingModelType"
    )
    """The type of reranking model to use. CUSTOM uses a specified model, MANAGED uses the service default. If not
    specified, defaults to MANAGED for managed embedding knowledge bases and NONE for custom embedding knowledge
    bases."""

    reranking_configuration: Optional[AgenticRetrieveRerankingConfiguration] = Field(
        default=UNSET, alias="rerankingConfiguration"
    )
    max_agent_iteration: Optional[int] = Field(default=UNSET, alias="maxAgentIteration")
    """The maximum number of agent iterations for retrieval."""


class AgenticRetrieveConfigurationDict(TypedDict):
    foundation_model_type: NotRequired[FoundationModelTypeOrStr]
    foundation_model_configuration: NotRequired[FoundationModelConfigurationDict]
    reranking_model_type: NotRequired[RerankingModelTypeAmazonBedrockOperationsApiOrStr]
    reranking_configuration: NotRequired[AgenticRetrieveRerankingConfigurationDict]
    max_agent_iteration: NotRequired[int]
