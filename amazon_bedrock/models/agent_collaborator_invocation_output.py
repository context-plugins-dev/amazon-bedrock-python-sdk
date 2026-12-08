from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_collaborator_output_payload import AgentCollaboratorOutputPayload, AgentCollaboratorOutputPayloadDict
from .metadata import Metadata, MetadataDict


class AgentCollaboratorInvocationOutput(SdkBaseModel):
    agent_collaborator_name: Optional[str] = Field(default=UNSET, alias="agentCollaboratorName")
    """The output's agent collaborator name."""

    agent_collaborator_alias_arn: Optional[str] = Field(default=UNSET, alias="agentCollaboratorAliasArn")
    """The output's agent collaborator alias ARN."""

    output: Optional[AgentCollaboratorOutputPayload] = UNSET
    metadata: Optional[Metadata] = UNSET


class AgentCollaboratorInvocationOutputDict(TypedDict):
    agent_collaborator_name: NotRequired[str]
    agent_collaborator_alias_arn: NotRequired[str]
    output: NotRequired[AgentCollaboratorOutputPayloadDict]
    metadata: NotRequired[MetadataDict]
