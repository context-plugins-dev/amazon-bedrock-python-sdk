from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_agent_collaborator_output_payload import TypeAgentCollaboratorOutputPayloadOrStr
from .return_control_payload import ReturnControlPayload, ReturnControlPayloadDict


class AgentCollaboratorOutputPayload(SdkBaseModel):
    type_: Optional[TypeAgentCollaboratorOutputPayloadOrStr] = Field(default=UNSET, alias="type")
    """The type of output."""

    text: Optional[str] = UNSET
    """Text output."""

    return_control_payload: Optional[ReturnControlPayload] = Field(default=UNSET, alias="returnControlPayload")


class AgentCollaboratorOutputPayloadDict(TypedDict):
    type_: NotRequired[TypeAgentCollaboratorOutputPayloadOrStr]
    text: NotRequired[str]
    return_control_payload: NotRequired[ReturnControlPayloadDict]
