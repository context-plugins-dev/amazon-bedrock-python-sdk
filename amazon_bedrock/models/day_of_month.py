from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DayOfMonth(SdkBaseModel):
    """Exactly one member is set."""

    day_number: Optional[int] = Field(default=UNSET, alias="dayNumber")
    """A specific day of the month, from 1 to 28. Values are capped at 28, so a monthly sync runs in every month,
    including February."""

    last_day_of_month: Optional[dict[str, Any]] = Field(default=UNSET, alias="lastDayOfMonth")


class DayOfMonthDict(TypedDict):
    day_number: NotRequired[int]
    last_day_of_month: NotRequired[dict[str, Any]]
