from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logs_source import CloudWatchLogsSource, CloudWatchLogsSourceDict
from .online_evaluation_config_source import OnlineEvaluationConfigSource, OnlineEvaluationConfigSourceDict


class DataSourceConfig(SdkBaseModel):
    """Exactly one member is set."""

    cloud_watch_logs: Optional[CloudWatchLogsSource] = Field(default=UNSET, alias="cloudWatchLogs")
    online_evaluation_config_source: Optional[OnlineEvaluationConfigSource] = Field(
        default=UNSET, alias="onlineEvaluationConfigSource"
    )


class DataSourceConfigDict(TypedDict):
    cloud_watch_logs: NotRequired[CloudWatchLogsSourceDict]
    online_evaluation_config_source: NotRequired[OnlineEvaluationConfigSourceDict]
