from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_collaborator import AgentCollaborator, AgentCollaboratorDict


class AssociateAgentCollaboratorResponse(SdkBaseModel):
    agent_collaborator: AgentCollaborator = Field(alias="agentCollaborator")


class AssociateAgentCollaboratorResponseDict(TypedDict):
    agent_collaborator: AgentCollaboratorDict
