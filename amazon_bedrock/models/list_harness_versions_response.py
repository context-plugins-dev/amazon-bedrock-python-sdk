from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_version_summary import HarnessVersionSummary, HarnessVersionSummaryDict


class ListHarnessVersionsResponse(SdkBaseModel):
    harness_versions: list[HarnessVersionSummary] = Field(alias="harnessVersions")
    """The list of harness version summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""


class ListHarnessVersionsResponseDict(TypedDict):
    harness_versions: list[HarnessVersionSummaryDict]
    next_token: NotRequired[str]
