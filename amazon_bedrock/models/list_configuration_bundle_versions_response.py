from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_bundle_version_summary import (
    ConfigurationBundleVersionSummary,
    ConfigurationBundleVersionSummaryDict,
)


class ListConfigurationBundleVersionsResponse(SdkBaseModel):
    versions: list[ConfigurationBundleVersionSummary]
    """The list of configuration bundle version summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListConfigurationBundleVersionsResponseDict(TypedDict):
    versions: list[ConfigurationBundleVersionSummaryDict]
    next_token: NotRequired[str]
