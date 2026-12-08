from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invocation_input_member import InvocationInputMember, InvocationInputMemberDict


class InlineAgentReturnControlPayload(SdkBaseModel):
    invocation_inputs: Optional[list[InvocationInputMember]] = Field(default=UNSET, alias="invocationInputs")
    """A list of objects that contain information about the parameters and inputs that need to be sent into the API
    operation or function, based on what the agent determines from its session with the user."""

    invocation_id: Optional[str] = Field(default=UNSET, alias="invocationId")
    """The identifier of the action group invocation."""


class InlineAgentReturnControlPayloadDict(TypedDict):
    invocation_inputs: NotRequired[list[InvocationInputMemberDict]]
    invocation_id: NotRequired[str]
