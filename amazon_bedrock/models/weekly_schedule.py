from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.day_of_week import DayOfWeekOrStr


class WeeklySchedule(SdkBaseModel):
    day_of_week: DayOfWeekOrStr = Field(alias="dayOfWeek")
    """The day of the week on which the weekly sync runs."""


class WeeklyScheduleDict(TypedDict):
    day_of_week: DayOfWeekOrStr
