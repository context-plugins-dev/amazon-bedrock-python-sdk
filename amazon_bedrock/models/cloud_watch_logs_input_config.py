from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchLogsInputConfig(SdkBaseModel):
    log_group_names: Optional[list[str]] = Field(default=UNSET, alias="logGroupNames")
    """The list of CloudWatch log group names to monitor for agent traces."""

    log_group_name_prefixes: Optional[list[str]] = Field(default=UNSET, alias="logGroupNamePrefixes")
    """The list of CloudWatch log group name prefixes to monitor for agent traces. Specify this instead of logGroupNames
    to match log groups by prefix. Specify either logGroupNames or logGroupNamePrefixes, not both. One of the two is
    required."""

    service_names: list[str] = Field(alias="serviceNames")
    """The list of service names to filter traces within the specified log groups. Used to identify relevant agent
    sessions."""


class CloudWatchLogsInputConfigDict(TypedDict):
    log_group_names: NotRequired[list[str]]
    log_group_name_prefixes: NotRequired[list[str]]
    service_names: list[str]
