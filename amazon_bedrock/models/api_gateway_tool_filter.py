from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.method_api_gateway_tool_filter import MethodApiGatewayToolFilterOrStr


class ApiGatewayToolFilter(SdkBaseModel):
    filter_path: str = Field(alias="filterPath")
    """Resource path to match in the REST API. Supports exact paths (for example, /pets) or wildcard paths (for example,
    /pets/* to match all paths under /pets). Must match existing paths in the REST API."""

    methods: list[MethodApiGatewayToolFilterOrStr]
    """The methods to filter for."""


class ApiGatewayToolFilterDict(TypedDict):
    filter_path: str
    methods: list[MethodApiGatewayToolFilterOrStr]
