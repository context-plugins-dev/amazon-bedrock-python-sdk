from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_external_sources_retrieve_and_generate_configuration import (
    BedrockAgentRuntimeExternalSourcesRetrieveAndGenerateConfiguration,
    BedrockAgentRuntimeExternalSourcesRetrieveAndGenerateConfigurationDict,
)
from .bedrock_agent_runtime_knowledge_base_retrieve_and_generate_configuration import (
    BedrockAgentRuntimeKnowledgeBaseRetrieveAndGenerateConfiguration,
    BedrockAgentRuntimeKnowledgeBaseRetrieveAndGenerateConfigurationDict,
)
from .enums.type_bedrock_agent_runtime_retrieve_and_generate_configuration import (
    TypeBedrockAgentRuntimeRetrieveAndGenerateConfigurationOrStr,
)


class BedrockAgentRuntimeRetrieveAndGenerateConfiguration(SdkBaseModel):
    type_: TypeBedrockAgentRuntimeRetrieveAndGenerateConfigurationOrStr = Field(alias="type")
    """The type of resource that contains your data for retrieving information and generating responses. If you choose
    to use EXTERNAL_SOURCES, then currently only Anthropic Claude 3 Sonnet models for knowledge bases are supported."""

    knowledge_base_configuration: Optional[BedrockAgentRuntimeKnowledgeBaseRetrieveAndGenerateConfiguration] = Field(
        default=UNSET, alias="knowledgeBaseConfiguration"
    )
    external_sources_configuration: Optional[
        BedrockAgentRuntimeExternalSourcesRetrieveAndGenerateConfiguration
    ] = Field(default=UNSET, alias="externalSourcesConfiguration")


class BedrockAgentRuntimeRetrieveAndGenerateConfigurationDict(TypedDict):
    type_: TypeBedrockAgentRuntimeRetrieveAndGenerateConfigurationOrStr
    knowledge_base_configuration: NotRequired[BedrockAgentRuntimeKnowledgeBaseRetrieveAndGenerateConfigurationDict]
    external_sources_configuration: NotRequired[BedrockAgentRuntimeExternalSourcesRetrieveAndGenerateConfigurationDict]
