from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_based_trigger import MessageBasedTrigger, MessageBasedTriggerDict
from .time_based_trigger import TimeBasedTrigger, TimeBasedTriggerDict
from .token_based_trigger import TokenBasedTrigger, TokenBasedTriggerDict


class TriggerCondition(SdkBaseModel):
    """Exactly one member is set."""

    message_based_trigger: Optional[MessageBasedTrigger] = Field(default=UNSET, alias="messageBasedTrigger")
    token_based_trigger: Optional[TokenBasedTrigger] = Field(default=UNSET, alias="tokenBasedTrigger")
    time_based_trigger: Optional[TimeBasedTrigger] = Field(default=UNSET, alias="timeBasedTrigger")


class TriggerConditionDict(TypedDict):
    message_based_trigger: NotRequired[MessageBasedTriggerDict]
    token_based_trigger: NotRequired[TokenBasedTriggerDict]
    time_based_trigger: NotRequired[TimeBasedTriggerDict]
