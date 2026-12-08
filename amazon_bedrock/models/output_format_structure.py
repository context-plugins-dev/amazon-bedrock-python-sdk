from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .json_schema_definition import JsonSchemaDefinition, JsonSchemaDefinitionDict


class OutputFormatStructure(SdkBaseModel):
    """Exactly one member is set."""

    json_schema: Optional[JsonSchemaDefinition] = Field(default=UNSET, alias="jsonSchema")


class OutputFormatStructureDict(TypedDict):
    json_schema: NotRequired[JsonSchemaDefinitionDict]
