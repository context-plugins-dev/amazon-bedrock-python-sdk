from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role_message_start_event import RoleMessageStartEventOrStr


class MessageStartEvent(SdkBaseModel):
    role: RoleMessageStartEventOrStr
    """The role for the message."""


class MessageStartEventDict(TypedDict):
    role: RoleMessageStartEventOrStr
