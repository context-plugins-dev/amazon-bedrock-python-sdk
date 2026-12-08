from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_group_state import ActionGroupStateOrStr


class ActionGroupSummary(SdkBaseModel):
    action_group_id: str = Field(alias="actionGroupId")
    """The unique identifier of the action group."""

    action_group_name: str = Field(alias="actionGroupName")
    """The name of the action group."""

    action_group_state: ActionGroupStateOrStr = Field(alias="actionGroupState")
    """Specifies whether the action group is available for the agent to invoke or not when sending an InvokeAgent
    request."""

    description: Optional[str] = UNSET
    """The description of the action group."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the action group was last updated."""


class ActionGroupSummaryDict(TypedDict):
    action_group_id: str
    action_group_name: str
    action_group_state: ActionGroupStateOrStr
    description: NotRequired[str]
    updated_at: RFC3339DateTime
