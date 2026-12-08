from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_retrieve_and_generate_configuration import (
    BedrockAgentRuntimeRetrieveAndGenerateConfiguration,
    BedrockAgentRuntimeRetrieveAndGenerateConfigurationDict,
)
from .retrieve_and_generate_input import RetrieveAndGenerateInput, RetrieveAndGenerateInputDict
from .retrieve_and_generate_session_configuration import (
    RetrieveAndGenerateSessionConfiguration,
    RetrieveAndGenerateSessionConfigurationDict,
)
from .user_context import UserContext, UserContextDict


class RetrieveAndGenerateStreamRequest(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The unique identifier of the session. When you first make a RetrieveAndGenerate request, Amazon Bedrock
    automatically generates this value. You must reuse this value for all subsequent requests in the same conversational
    session. This value allows Amazon Bedrock to maintain context and knowledge from previous interactions. You can't
    explicitly set the sessionId yourself."""

    input: RetrieveAndGenerateInput
    retrieve_and_generate_configuration: Optional[BedrockAgentRuntimeRetrieveAndGenerateConfiguration] = Field(
        default=UNSET, alias="retrieveAndGenerateConfiguration"
    )
    session_configuration: Optional[RetrieveAndGenerateSessionConfiguration] = Field(
        default=UNSET, alias="sessionConfiguration"
    )
    user_context: Optional[UserContext] = Field(default=UNSET, alias="userContext")


class RetrieveAndGenerateStreamRequestDict(TypedDict):
    session_id: NotRequired[str]
    input: RetrieveAndGenerateInputDict
    retrieve_and_generate_configuration: NotRequired[BedrockAgentRuntimeRetrieveAndGenerateConfigurationDict]
    session_configuration: NotRequired[RetrieveAndGenerateSessionConfigurationDict]
    user_context: NotRequired[UserContextDict]
