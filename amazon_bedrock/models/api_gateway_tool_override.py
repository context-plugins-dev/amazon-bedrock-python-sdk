from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.method import MethodOrStr


class ApiGatewayToolOverride(SdkBaseModel):
    name: str
    """The name of tool. Identifies the tool in the Model Context Protocol."""

    description: Optional[str] = UNSET
    """The description of the tool. Provides information about the purpose and usage of the tool. If not provided, uses
    the description from the API's OpenAPI specification."""

    path: str
    """Resource path in the REST API (e.g., /pets). Must explicitly match an existing path in the REST API."""

    method: MethodOrStr
    """The HTTP method to expose for the specified path."""


class ApiGatewayToolOverrideDict(TypedDict):
    name: str
    description: NotRequired[str]
    path: str
    method: MethodOrStr
