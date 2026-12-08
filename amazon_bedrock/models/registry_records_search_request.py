from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegistryRecordsSearchRequest(SdkBaseModel):
    search_query: str = Field(alias="searchQuery")
    """The search query to find matching registry records."""

    registry_ids: list[str] = Field(alias="registryIds")
    """The list of registry identifiers to search within. Currently, you can specify exactly one registry identifier.
    You can provide either the full Amazon Web Services Resource Name (ARN) or the 12-character alphanumeric registry
    ID."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of records to return in a single call. Valid values are 1 through 20. The default value is
    10."""

    filters: Optional[dict[str, Any]] = UNSET
    """A metadata filter expression to narrow search results. Uses structured JSON operators including field-level
    operators ($eq, $ne, $in) and logical operators ($and, $or) on filterable fields (name, descriptorType, version).
    For example, to filter by descriptor type: {"descriptorType": {"$eq": "MCP"}}. To combine filters: {"$and":
    [{"descriptorType": {"$eq": "MCP"}}, {"name": {"$eq": "my-tool"}}]}."""


class RegistryRecordsSearchRequestDict(TypedDict):
    search_query: str
    registry_ids: list[str]
    max_results: NotRequired[int]
    filters: NotRequired[dict[str, Any]]
