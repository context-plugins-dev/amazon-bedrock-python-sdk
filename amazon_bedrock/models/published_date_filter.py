from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PublishedDateFilter(SdkBaseModel):
    published_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="publishedAfter")
    """The earliest publication time of the results, inclusive."""

    published_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="publishedBefore")
    """The latest publication time of the results, inclusive. A date without a time, such as one passed to the AWS CLI,
    means midnight UTC. To include a whole day, use the last second of that day, for example 2026-01-31T23:59:59Z."""


class PublishedDateFilterDict(TypedDict):
    published_after: NotRequired[RFC3339DateTime]
    published_before: NotRequired[RFC3339DateTime]
