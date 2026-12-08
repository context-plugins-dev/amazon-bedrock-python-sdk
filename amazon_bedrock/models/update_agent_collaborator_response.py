from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_collaborator import AgentCollaborator, AgentCollaboratorDict


class UpdateAgentCollaboratorResponse(SdkBaseModel):
    agent_collaborator: AgentCollaborator = Field(alias="agentCollaborator")


class UpdateAgentCollaboratorResponseDict(TypedDict):
    agent_collaborator: AgentCollaboratorDict
