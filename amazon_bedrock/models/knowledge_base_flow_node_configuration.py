from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_guardrail_configuration import (
    BedrockAgentGuardrailConfiguration,
    BedrockAgentGuardrailConfigurationDict,
)
from .bedrock_agent_vector_search_reranking_configuration import (
    BedrockAgentVectorSearchRerankingConfiguration,
    BedrockAgentVectorSearchRerankingConfigurationDict,
)
from .knowledge_base_orchestration_configuration import (
    KnowledgeBaseOrchestrationConfiguration,
    KnowledgeBaseOrchestrationConfigurationDict,
)
from .knowledge_base_prompt_template import KnowledgeBasePromptTemplate, KnowledgeBasePromptTemplateDict
from .prompt_inference_configuration import PromptInferenceConfiguration, PromptInferenceConfigurationDict


class KnowledgeBaseFlowNodeConfiguration(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base to query."""

    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The unique identifier of the model or inference profile to use to generate a response from the query results.
    Omit this field if you want to return the retrieved results as an array."""

    guardrail_configuration: Optional[BedrockAgentGuardrailConfiguration] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )
    number_of_results: Optional[int] = Field(default=UNSET, alias="numberOfResults")
    """The number of results to retrieve from the knowledge base."""

    prompt_template: Optional[KnowledgeBasePromptTemplate] = Field(default=UNSET, alias="promptTemplate")
    inference_configuration: Optional[PromptInferenceConfiguration] = Field(
        default=UNSET, alias="inferenceConfiguration"
    )
    """Exactly one member is set."""

    reranking_configuration: Optional[BedrockAgentVectorSearchRerankingConfiguration] = Field(
        default=UNSET, alias="rerankingConfiguration"
    )
    orchestration_configuration: Optional[KnowledgeBaseOrchestrationConfiguration] = Field(
        default=UNSET, alias="orchestrationConfiguration"
    )


class KnowledgeBaseFlowNodeConfigurationDict(TypedDict):
    knowledge_base_id: str
    model_id: NotRequired[str]
    guardrail_configuration: NotRequired[BedrockAgentGuardrailConfigurationDict]
    number_of_results: NotRequired[int]
    prompt_template: NotRequired[KnowledgeBasePromptTemplateDict]
    inference_configuration: NotRequired[PromptInferenceConfigurationDict]
    reranking_configuration: NotRequired[BedrockAgentVectorSearchRerankingConfigurationDict]
    orchestration_configuration: NotRequired[KnowledgeBaseOrchestrationConfigurationDict]
