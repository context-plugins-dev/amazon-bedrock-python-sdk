from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.messages import MessagesOrStr
from .enums.system import SystemOrStr


class SelectiveContentGuarding(SdkBaseModel):
    system: Optional[SystemOrStr] = UNSET
    """Selective guarding mode for system prompts."
    """

    messages: Optional[MessagesOrStr] = UNSET
    """Selective guarding mode for user messages."""


class SelectiveContentGuardingDict(TypedDict):
    system: NotRequired[SystemOrStr]
    messages: NotRequired[MessagesOrStr]
