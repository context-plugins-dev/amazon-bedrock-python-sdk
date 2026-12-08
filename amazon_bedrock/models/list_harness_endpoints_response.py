from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_endpoint import HarnessEndpoint, HarnessEndpointDict


class ListHarnessEndpointsResponse(SdkBaseModel):
    endpoints: list[HarnessEndpoint]
    """The list of harness endpoints."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""


class ListHarnessEndpointsResponseDict(TypedDict):
    endpoints: list[HarnessEndpointDict]
    next_token: NotRequired[str]
