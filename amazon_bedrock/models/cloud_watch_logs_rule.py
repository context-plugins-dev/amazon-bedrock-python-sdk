from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logs_filter import CloudWatchLogsFilter, CloudWatchLogsFilterDict


class CloudWatchLogsRule(SdkBaseModel):
    filters: Optional[list[CloudWatchLogsFilter]] = UNSET
    """The list of filters to apply when reading agent traces."""


class CloudWatchLogsRuleDict(TypedDict):
    filters: NotRequired[list[CloudWatchLogsFilterDict]]
