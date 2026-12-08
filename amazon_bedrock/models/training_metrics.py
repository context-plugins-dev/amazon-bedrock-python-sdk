from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrainingMetrics(SdkBaseModel):
    training_loss: Optional[float] = Field(default=UNSET, alias="trainingLoss")
    """Loss metric associated with the custom job."""


class TrainingMetricsDict(TypedDict):
    training_loss: NotRequired[float]
