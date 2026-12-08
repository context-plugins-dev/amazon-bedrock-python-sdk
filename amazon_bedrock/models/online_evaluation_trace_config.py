from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OnlineEvaluationTraceConfig(SdkBaseModel):
    online_evaluation_config_arn: str = Field(alias="onlineEvaluationConfigArn")
    """The ARN of the online evaluation configuration to reuse sessions from."""

    start_time: str = Field(alias="startTime")
    """The start time of the time range. Only sessions evaluated at or after this timestamp are included."""

    end_time: str = Field(alias="endTime")
    """The end time of the time range. Only sessions evaluated before this timestamp are included."""


class OnlineEvaluationTraceConfigDict(TypedDict):
    online_evaluation_config_arn: str
    start_time: str
    end_time: str
