from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.decision import DecisionOrStr
from .enums.type_harness_hook_event import TypeHarnessHookEventOrStr


class HarnessHookEvent(SdkBaseModel):
    hook_event_id: str = Field(alias="hookEventId")
    """The unique identifier for this hook event."""

    name: str
    """The name of the hook that ran."""

    type_: TypeHarnessHookEventOrStr = Field(alias="type")
    """The type of lifecycle hook event."""

    decision: Optional[DecisionOrStr] = UNSET
    """The decision applied to the hook event. This field is present only for blocking Lambda targets."""

    reason: Optional[str] = UNSET
    """The optional reason for the applied decision."""


class HarnessHookEventDict(TypedDict):
    hook_event_id: str
    name: str
    type_: TypeHarnessHookEventOrStr
    decision: NotRequired[DecisionOrStr]
    reason: NotRequired[str]
