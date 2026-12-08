from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Insight(SdkBaseModel):
    insight_id: str = Field(alias="insightId")
    """The unique identifier of the insight to run."""


class InsightDict(TypedDict):
    insight_id: str
