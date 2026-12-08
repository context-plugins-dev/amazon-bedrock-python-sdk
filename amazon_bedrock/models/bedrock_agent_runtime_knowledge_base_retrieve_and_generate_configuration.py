from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_generation_configuration import (
    BedrockAgentRuntimeGenerationConfiguration,
    BedrockAgentRuntimeGenerationConfigurationDict,
)
from .bedrock_agent_runtime_knowledge_base_retrieval_configuration import (
    BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration,
    BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict,
)
from .bedrock_agent_runtime_orchestration_configuration import (
    BedrockAgentRuntimeOrchestrationConfiguration,
    BedrockAgentRuntimeOrchestrationConfigurationDict,
)


class BedrockAgentRuntimeKnowledgeBaseRetrieveAndGenerateConfiguration(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base that is queried."""

    model_arn: str = Field(alias="modelArn")
    """The ARN of the foundation model or inference profile used to generate a response."""

    retrieval_configuration: Optional[BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration] = Field(
        default=UNSET, alias="retrievalConfiguration"
    )
    generation_configuration: Optional[BedrockAgentRuntimeGenerationConfiguration] = Field(
        default=UNSET, alias="generationConfiguration"
    )
    orchestration_configuration: Optional[BedrockAgentRuntimeOrchestrationConfiguration] = Field(
        default=UNSET, alias="orchestrationConfiguration"
    )


class BedrockAgentRuntimeKnowledgeBaseRetrieveAndGenerateConfigurationDict(TypedDict):
    knowledge_base_id: str
    model_arn: str
    retrieval_configuration: NotRequired[BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict]
    generation_configuration: NotRequired[BedrockAgentRuntimeGenerationConfigurationDict]
    orchestration_configuration: NotRequired[BedrockAgentRuntimeOrchestrationConfigurationDict]
