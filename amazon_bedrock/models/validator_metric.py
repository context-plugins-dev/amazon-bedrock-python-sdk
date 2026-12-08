from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidatorMetric(SdkBaseModel):
    validation_loss: Optional[float] = Field(default=UNSET, alias="validationLoss")
    """The validation loss associated with this validator."""


class ValidatorMetricDict(TypedDict):
    validation_loss: NotRequired[float]
