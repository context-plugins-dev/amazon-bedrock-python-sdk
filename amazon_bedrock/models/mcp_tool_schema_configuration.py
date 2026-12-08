from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_configuration import S3Configuration, S3ConfigurationDict


class McpToolSchemaConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[S3Configuration] = UNSET
    inline_payload: Optional[str] = Field(default=UNSET, alias="inlinePayload")
    """The inline payload containing the MCP tool schema definition."""


class McpToolSchemaConfigurationDict(TypedDict):
    s3: NotRequired[S3ConfigurationDict]
    inline_payload: NotRequired[str]
