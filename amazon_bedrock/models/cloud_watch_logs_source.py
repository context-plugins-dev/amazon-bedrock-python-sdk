from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_filter_config import CloudWatchFilterConfig, CloudWatchFilterConfigDict


class CloudWatchLogsSource(SdkBaseModel):
    service_names: list[str] = Field(alias="serviceNames")
    """The list of agent service names to filter traces within the specified log groups."""

    log_group_names: Optional[list[str]] = Field(default=UNSET, alias="logGroupNames")
    """The list of CloudWatch log group names to read agent traces from. Maximum of 10 log groups."""

    log_group_name_prefixes: Optional[list[str]] = Field(default=UNSET, alias="logGroupNamePrefixes")
    """The list of CloudWatch log group name prefixes to read agent traces from. Specify this instead of logGroupNames
    to match log groups by prefix. Maximum of 5 prefixes. Specify either logGroupNames or logGroupNamePrefixes, not
    both. One of the two is required."""

    filter_config: Optional[CloudWatchFilterConfig] = Field(default=UNSET, alias="filterConfig")


class CloudWatchLogsSourceDict(TypedDict):
    service_names: list[str]
    log_group_names: NotRequired[list[str]]
    log_group_name_prefixes: NotRequired[list[str]]
    filter_config: NotRequired[CloudWatchFilterConfigDict]
