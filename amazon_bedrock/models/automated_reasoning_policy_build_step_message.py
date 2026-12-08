from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.message_type import MessageTypeOrStr


class AutomatedReasoningPolicyBuildStepMessage(SdkBaseModel):
    message: str
    """The content of the message, describing what occurred during the build step."""

    message_type: MessageTypeOrStr = Field(alias="messageType")
    """The type of message (e.g., INFO, WARNING, ERROR) indicating its severity and purpose."""


class AutomatedReasoningPolicyBuildStepMessageDict(TypedDict):
    message: str
    message_type: MessageTypeOrStr
