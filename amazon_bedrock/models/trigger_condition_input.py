from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_based_trigger_input import MessageBasedTriggerInput, MessageBasedTriggerInputDict
from .time_based_trigger_input import TimeBasedTriggerInput, TimeBasedTriggerInputDict
from .token_based_trigger_input import TokenBasedTriggerInput, TokenBasedTriggerInputDict


class TriggerConditionInput(SdkBaseModel):
    """Exactly one member is set."""

    message_based_trigger: Optional[MessageBasedTriggerInput] = Field(default=UNSET, alias="messageBasedTrigger")
    token_based_trigger: Optional[TokenBasedTriggerInput] = Field(default=UNSET, alias="tokenBasedTrigger")
    time_based_trigger: Optional[TimeBasedTriggerInput] = Field(default=UNSET, alias="timeBasedTrigger")


class TriggerConditionInputDict(TypedDict):
    message_based_trigger: NotRequired[MessageBasedTriggerInputDict]
    token_based_trigger: NotRequired[TokenBasedTriggerInputDict]
    time_based_trigger: NotRequired[TimeBasedTriggerInputDict]
