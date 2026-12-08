from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_collaborator_input_payload import AgentCollaboratorInputPayload, AgentCollaboratorInputPayloadDict


class AgentCollaboratorInvocationInput(SdkBaseModel):
    agent_collaborator_name: Optional[str] = Field(default=UNSET, alias="agentCollaboratorName")
    """The collaborator's name."""

    agent_collaborator_alias_arn: Optional[str] = Field(default=UNSET, alias="agentCollaboratorAliasArn")
    """The collaborator's alias ARN."""

    input: Optional[AgentCollaboratorInputPayload] = UNSET


class AgentCollaboratorInvocationInputDict(TypedDict):
    agent_collaborator_name: NotRequired[str]
    agent_collaborator_alias_arn: NotRequired[str]
    input: NotRequired[AgentCollaboratorInputPayloadDict]
