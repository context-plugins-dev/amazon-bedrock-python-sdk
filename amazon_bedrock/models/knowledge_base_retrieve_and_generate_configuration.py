from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .generation_configuration import GenerationConfiguration, GenerationConfigurationDict
from .knowledge_base_retrieval_configuration import (
    KnowledgeBaseRetrievalConfiguration,
    KnowledgeBaseRetrievalConfigurationDict,
)
from .orchestration_configuration import OrchestrationConfiguration, OrchestrationConfigurationDict


class KnowledgeBaseRetrieveAndGenerateConfiguration(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base."""

    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the foundation model or inference profile used to generate responses."""

    retrieval_configuration: Optional[KnowledgeBaseRetrievalConfiguration] = Field(
        default=UNSET, alias="retrievalConfiguration"
    )
    generation_configuration: Optional[GenerationConfiguration] = Field(default=UNSET, alias="generationConfiguration")
    orchestration_configuration: Optional[OrchestrationConfiguration] = Field(
        default=UNSET, alias="orchestrationConfiguration"
    )


class KnowledgeBaseRetrieveAndGenerateConfigurationDict(TypedDict):
    knowledge_base_id: str
    model_arn: str
    retrieval_configuration: NotRequired[KnowledgeBaseRetrievalConfigurationDict]
    generation_configuration: NotRequired[GenerationConfigurationDict]
    orchestration_configuration: NotRequired[OrchestrationConfigurationDict]
