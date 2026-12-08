from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_knowledge_base_retrieval_configuration import (
    BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration,
    BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict,
)
from .guardrail_configuration import GuardrailConfiguration, GuardrailConfigurationDict
from .knowledge_base_query import KnowledgeBaseQuery, KnowledgeBaseQueryDict
from .user_context import UserContext, UserContextDict


class KnowledgebasesRetrieveRequest(SdkBaseModel):
    retrieval_query: KnowledgeBaseQuery = Field(alias="retrievalQuery")
    retrieval_configuration: Optional[BedrockAgentRuntimeKnowledgeBaseRetrievalConfiguration] = Field(
        default=UNSET, alias="retrievalConfiguration"
    )
    guardrail_configuration: Optional[GuardrailConfiguration] = Field(default=UNSET, alias="guardrailConfiguration")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more results than can fit in the response, the response returns a nextToken. Use this token in the
    nextToken field of another request to retrieve the next batch of results."""

    user_context: Optional[UserContext] = Field(default=UNSET, alias="userContext")


class KnowledgebasesRetrieveRequestDict(TypedDict):
    retrieval_query: KnowledgeBaseQueryDict
    retrieval_configuration: NotRequired[BedrockAgentRuntimeKnowledgeBaseRetrievalConfigurationDict]
    guardrail_configuration: NotRequired[GuardrailConfigurationDict]
    next_token: NotRequired[str]
    user_context: NotRequired[UserContextDict]
