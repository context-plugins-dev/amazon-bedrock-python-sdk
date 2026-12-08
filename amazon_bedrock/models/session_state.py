from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_knowledge_base_configuration import (
    BedrockAgentRuntimeKnowledgeBaseConfiguration,
    BedrockAgentRuntimeKnowledgeBaseConfigurationDict,
)
from .conversation_history import ConversationHistory, ConversationHistoryDict
from .input_file import InputFile, InputFileDict
from .invocation_result_member import InvocationResultMember, InvocationResultMemberDict


class SessionState(SdkBaseModel):
    session_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="sessionAttributes")
    """Contains attributes that persist across a session and the values of those attributes. If sessionAttributes are
    passed to a supervisor agent in multi-agent collaboration, it will be forwarded to all agent collaborators."""

    prompt_session_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="promptSessionAttributes")
    """Contains attributes that persist across a prompt and the values of those attributes. In orchestration prompt
    template, these attributes replace the $prompt_session_attributes$ placeholder variable. For more information, see
    Prompt template placeholder variables. In multi-agent collaboration, the promptSessionAttributes will only be used
    by supervisor agent when $prompt_session_attributes$ is present in prompt template."""

    return_control_invocation_results: Optional[list[InvocationResultMember]] = Field(
        default=UNSET, alias="returnControlInvocationResults"
    )
    """Contains information about the results from the action group invocation. For more information, see Return control
    to the agent developer and Control session context. If you include this field, the inputText field will be
    ignored."""

    invocation_id: Optional[str] = Field(default=UNSET, alias="invocationId")
    """The identifier of the invocation of an action. This value must match the invocationId returned in the InvokeAgent
    response for the action whose results are provided in the returnControlInvocationResults field. For more
    information, see Return control to the agent developer and Control session context."""

    files: Optional[list[InputFile]] = UNSET
    """Contains information about the files used by code interpreter."""

    knowledge_base_configurations: Optional[list[BedrockAgentRuntimeKnowledgeBaseConfiguration]] = Field(
        default=UNSET, alias="knowledgeBaseConfigurations"
    )
    """An array of configurations, each of which applies to a knowledge base attached to the agent."""

    conversation_history: Optional[ConversationHistory] = Field(default=UNSET, alias="conversationHistory")


class SessionStateDict(TypedDict):
    session_attributes: NotRequired[dict[str, str]]
    prompt_session_attributes: NotRequired[dict[str, str]]
    return_control_invocation_results: NotRequired[list[InvocationResultMemberDict]]
    invocation_id: NotRequired[str]
    files: NotRequired[list[InputFileDict]]
    knowledge_base_configurations: NotRequired[list[BedrockAgentRuntimeKnowledgeBaseConfigurationDict]]
    conversation_history: NotRequired[ConversationHistoryDict]
