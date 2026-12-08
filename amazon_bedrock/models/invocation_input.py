from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_group_invocation_input import ActionGroupInvocationInput, ActionGroupInvocationInputDict
from .agent_collaborator_invocation_input import AgentCollaboratorInvocationInput, AgentCollaboratorInvocationInputDict
from .code_interpreter_invocation_input import CodeInterpreterInvocationInput, CodeInterpreterInvocationInputDict
from .enums.invocation_type import InvocationTypeOrStr
from .knowledge_base_lookup_input import KnowledgeBaseLookupInput, KnowledgeBaseLookupInputDict


class InvocationInput(SdkBaseModel):
    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The unique identifier of the trace."""

    invocation_type: Optional[InvocationTypeOrStr] = Field(default=UNSET, alias="invocationType")
    """Specifies whether the agent is invoking an action group or a knowledge base."""

    action_group_invocation_input: Optional[ActionGroupInvocationInput] = Field(
        default=UNSET, alias="actionGroupInvocationInput"
    )
    knowledge_base_lookup_input: Optional[KnowledgeBaseLookupInput] = Field(
        default=UNSET, alias="knowledgeBaseLookupInput"
    )
    code_interpreter_invocation_input: Optional[CodeInterpreterInvocationInput] = Field(
        default=UNSET, alias="codeInterpreterInvocationInput"
    )
    agent_collaborator_invocation_input: Optional[AgentCollaboratorInvocationInput] = Field(
        default=UNSET, alias="agentCollaboratorInvocationInput"
    )


class InvocationInputDict(TypedDict):
    trace_id: NotRequired[str]
    invocation_type: NotRequired[InvocationTypeOrStr]
    action_group_invocation_input: NotRequired[ActionGroupInvocationInputDict]
    knowledge_base_lookup_input: NotRequired[KnowledgeBaseLookupInputDict]
    code_interpreter_invocation_input: NotRequired[CodeInterpreterInvocationInputDict]
    agent_collaborator_invocation_input: NotRequired[AgentCollaboratorInvocationInputDict]
