from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_configuration import S3Configuration, S3ConfigurationDict
from .tool_definition import ToolDefinition, ToolDefinitionDict


class ToolSchema(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[S3Configuration] = UNSET
    inline_payload: Optional[list[ToolDefinition]] = Field(default=UNSET, alias="inlinePayload")
    """The inline payload of the tool schema. This payload contains the schema definition directly in the request."""


class ToolSchemaDict(TypedDict):
    s3: NotRequired[S3ConfigurationDict]
    inline_payload: NotRequired[list[ToolDefinitionDict]]
