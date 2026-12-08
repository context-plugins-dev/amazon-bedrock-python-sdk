from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_gateway_tool_filter import ApiGatewayToolFilter, ApiGatewayToolFilterDict
from .api_gateway_tool_override import ApiGatewayToolOverride, ApiGatewayToolOverrideDict


class ApiGatewayToolConfiguration(SdkBaseModel):
    tool_overrides: Optional[list[ApiGatewayToolOverride]] = Field(default=UNSET, alias="toolOverrides")
    """A list of explicit tool definitions with optional custom names and descriptions."""

    tool_filters: list[ApiGatewayToolFilter] = Field(alias="toolFilters")
    """A list of path and method patterns to expose as tools using metadata from the REST API's OpenAPI
    specification."""


class ApiGatewayToolConfigurationDict(TypedDict):
    tool_overrides: NotRequired[list[ApiGatewayToolOverrideDict]]
    tool_filters: list[ApiGatewayToolFilterDict]
