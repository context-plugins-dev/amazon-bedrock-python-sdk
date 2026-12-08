from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_group_invocation_output import ActionGroupInvocationOutput, ActionGroupInvocationOutputDict
from .agent_collaborator_invocation_output import (
    AgentCollaboratorInvocationOutput,
    AgentCollaboratorInvocationOutputDict,
)
from .code_interpreter_invocation_output import CodeInterpreterInvocationOutput, CodeInterpreterInvocationOutputDict
from .enums.type_observation import TypeObservationOrStr
from .final_response import FinalResponse, FinalResponseDict
from .knowledge_base_lookup_output import KnowledgeBaseLookupOutput, KnowledgeBaseLookupOutputDict
from .reprompt_response import RepromptResponse, RepromptResponseDict


class Observation(SdkBaseModel):
    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The unique identifier of the trace."""

    type_: Optional[TypeObservationOrStr] = Field(default=UNSET, alias="type")
    """Specifies what kind of information the agent returns in the observation. The following values are possible.
    ACTION_GROUP – The agent returns the result of an action group. KNOWLEDGE_BASE – The agent returns information from
    a knowledge base. FINISH – The agent returns a final response to the user with no follow-up. ASK_USER – The agent
    asks the user a question. REPROMPT – The agent prompts the user again for the same information."""

    action_group_invocation_output: Optional[ActionGroupInvocationOutput] = Field(
        default=UNSET, alias="actionGroupInvocationOutput"
    )
    agent_collaborator_invocation_output: Optional[AgentCollaboratorInvocationOutput] = Field(
        default=UNSET, alias="agentCollaboratorInvocationOutput"
    )
    knowledge_base_lookup_output: Optional[KnowledgeBaseLookupOutput] = Field(
        default=UNSET, alias="knowledgeBaseLookupOutput"
    )
    final_response: Optional[FinalResponse] = Field(default=UNSET, alias="finalResponse")
    reprompt_response: Optional[RepromptResponse] = Field(default=UNSET, alias="repromptResponse")
    code_interpreter_invocation_output: Optional[CodeInterpreterInvocationOutput] = Field(
        default=UNSET, alias="codeInterpreterInvocationOutput"
    )


class ObservationDict(TypedDict):
    trace_id: NotRequired[str]
    type_: NotRequired[TypeObservationOrStr]
    action_group_invocation_output: NotRequired[ActionGroupInvocationOutputDict]
    agent_collaborator_invocation_output: NotRequired[AgentCollaboratorInvocationOutputDict]
    knowledge_base_lookup_output: NotRequired[KnowledgeBaseLookupOutputDict]
    final_response: NotRequired[FinalResponseDict]
    reprompt_response: NotRequired[RepromptResponseDict]
    code_interpreter_invocation_output: NotRequired[CodeInterpreterInvocationOutputDict]
