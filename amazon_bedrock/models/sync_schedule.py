from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .monthly_schedule import MonthlySchedule, MonthlyScheduleDict
from .weekly_schedule import WeeklySchedule, WeeklyScheduleDict


class SyncSchedule(SdkBaseModel):
    """Exactly one member is set."""

    daily: Optional[dict[str, Any]] = UNSET
    weekly: Optional[WeeklySchedule] = UNSET
    monthly: Optional[MonthlySchedule] = UNSET


class SyncScheduleDict(TypedDict):
    daily: NotRequired[dict[str, Any]]
    weekly: NotRequired[WeeklyScheduleDict]
    monthly: NotRequired[MonthlyScheduleDict]
