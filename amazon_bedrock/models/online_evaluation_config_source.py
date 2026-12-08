from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_filter_config import SessionFilterConfig, SessionFilterConfigDict


class OnlineEvaluationConfigSource(SdkBaseModel):
    online_evaluation_config_arn: str = Field(alias="onlineEvaluationConfigArn")
    """The Amazon Resource Name (ARN) of the online evaluation configuration to use as the session source."""

    time_range: Optional[SessionFilterConfig] = Field(default=UNSET, alias="timeRange")


class OnlineEvaluationConfigSourceDict(TypedDict):
    online_evaluation_config_arn: str
    time_range: NotRequired[SessionFilterConfigDict]
