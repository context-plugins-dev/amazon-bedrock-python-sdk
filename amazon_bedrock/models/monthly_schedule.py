from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .day_of_month import DayOfMonth, DayOfMonthDict


class MonthlySchedule(SdkBaseModel):
    day_of_month: DayOfMonth = Field(alias="dayOfMonth")
    """Exactly one member is set."""


class MonthlyScheduleDict(TypedDict):
    day_of_month: DayOfMonthDict
