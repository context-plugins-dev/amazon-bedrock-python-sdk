from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_filter import DomainFilter, DomainFilterDict
from .published_date_filter import PublishedDateFilter, PublishedDateFilterDict


class WebSearchFilters(SdkBaseModel):
    domain_filter: Optional[DomainFilter] = Field(default=UNSET, alias="domainFilter")
    published_date_filter: Optional[PublishedDateFilter] = Field(default=UNSET, alias="publishedDateFilter")


class WebSearchFiltersDict(TypedDict):
    domain_filter: NotRequired[DomainFilterDict]
    published_date_filter: NotRequired[PublishedDateFilterDict]
