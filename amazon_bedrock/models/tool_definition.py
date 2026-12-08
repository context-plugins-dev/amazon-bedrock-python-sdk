from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_definition import SchemaDefinition, SchemaDefinitionDict


class ToolDefinition(SdkBaseModel):
    name: str
    """The name of the tool. This name identifies the tool in the Model Context Protocol."""

    description: str
    """The description of the tool. This description provides information about the purpose and usage of the tool."""

    input_schema: SchemaDefinition = Field(alias="inputSchema")
    output_schema: Optional[SchemaDefinition] = Field(default=UNSET, alias="outputSchema")


class ToolDefinitionDict(TypedDict):
    name: str
    description: str
    input_schema: SchemaDefinitionDict
    output_schema: NotRequired[SchemaDefinitionDict]
