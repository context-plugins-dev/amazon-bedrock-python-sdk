from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logs_rule import CloudWatchLogsRule, CloudWatchLogsRuleDict


class CloudWatchLogsTraceConfig(SdkBaseModel):
    log_group_arns: list[str] = Field(alias="logGroupArns")
    """The list of CloudWatch log group ARNs to read agent traces from."""

    service_names: list[str] = Field(alias="serviceNames")
    """The list of service names to filter traces within the specified log groups."""

    start_time: str = Field(alias="startTime")
    """The start time of the time range to read traces from."""

    end_time: str = Field(alias="endTime")
    """The end time of the time range to read traces from."""

    rule: Optional[CloudWatchLogsRule] = UNSET


class CloudWatchLogsTraceConfigDict(TypedDict):
    log_group_arns: list[str]
    service_names: list[str]
    start_time: str
    end_time: str
    rule: NotRequired[CloudWatchLogsRuleDict]
