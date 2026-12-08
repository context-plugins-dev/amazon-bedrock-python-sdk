from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_configuration_summary import VpcConfigurationSummary, VpcConfigurationSummaryDict


class ListVpcConfigurationsResponse(SdkBaseModel):
    items: list[VpcConfigurationSummary]
    """A list of VPC configuration summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token to retrieve the next page of results, present when the total number of results exceeds the
    maximum number of results."""


class ListVpcConfigurationsResponseDict(TypedDict):
    items: list[VpcConfigurationSummaryDict]
    next_token: NotRequired[str]
