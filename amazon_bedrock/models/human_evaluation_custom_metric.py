from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HumanEvaluationCustomMetric(SdkBaseModel):
    name: str
    """The name of the metric. Your human evaluators will see this name in the evaluation UI."""

    description: Optional[str] = UNSET
    """An optional description of the metric. Use this parameter to provide more details about the metric."""

    rating_method: str = Field(alias="ratingMethod")
    """Choose how you want your human workers to evaluation your model. Valid values for rating methods are
    ThumbsUpDown, IndividualLikertScale,ComparisonLikertScale, ComparisonChoice, and ComparisonRank"""


class HumanEvaluationCustomMetricDict(TypedDict):
    name: str
    description: NotRequired[str]
    rating_method: str
