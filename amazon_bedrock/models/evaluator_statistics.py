from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluatorStatistics(SdkBaseModel):
    average_score: Optional[float] = Field(default=UNSET, alias="averageScore")
    """The average score across all evaluated sessions for this evaluator."""


class EvaluatorStatisticsDict(TypedDict):
    average_score: NotRequired[float]
