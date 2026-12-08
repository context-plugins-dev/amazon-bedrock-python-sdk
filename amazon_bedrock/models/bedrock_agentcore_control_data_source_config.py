from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logs_input_config import CloudWatchLogsInputConfig, CloudWatchLogsInputConfigDict


class BedrockAgentcoreControlDataSourceConfig(SdkBaseModel):
    """Exactly one member is set."""

    cloud_watch_logs: Optional[CloudWatchLogsInputConfig] = Field(default=UNSET, alias="cloudWatchLogs")


class BedrockAgentcoreControlDataSourceConfigDict(TypedDict):
    cloud_watch_logs: NotRequired[CloudWatchLogsInputConfigDict]
