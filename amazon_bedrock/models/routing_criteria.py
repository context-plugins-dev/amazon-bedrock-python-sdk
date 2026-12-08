from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RoutingCriteria(SdkBaseModel):
    response_quality_difference: float = Field(alias="responseQualityDifference")
    """The criteria's response quality difference."""


class RoutingCriteriaDict(TypedDict):
    response_quality_difference: float
