from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_schema_definition import TypeSchemaDefinitionOrStr


class SchemaDefinitionAmazonBedrockTargetsApi(SdkBaseModel):
    type_: TypeSchemaDefinitionOrStr = Field(alias="type")
    """The type of the schema definition. This field specifies the data type of the schema."""

    properties: Optional[dict[str, SchemaDefinitionAmazonBedrockTargetsApi]] = UNSET
    """The properties of the schema definition. These properties define the fields in the schema."""

    required: Optional[list[str]] = UNSET
    """The required fields in the schema definition. These fields must be provided when using the schema."""

    items: Optional[SchemaDefinitionAmazonBedrockTargetsApi] = UNSET
    description: Optional[str] = UNSET
    """The description of the schema definition. This description provides information about the purpose and usage of
    the schema."""


class SchemaDefinitionAmazonBedrockTargetsApiDict(TypedDict):
    type_: TypeSchemaDefinitionOrStr
    properties: NotRequired[dict[str, SchemaDefinitionAmazonBedrockTargetsApiDict]]
    required: NotRequired[list[str]]
    items: NotRequired[SchemaDefinitionAmazonBedrockTargetsApiDict]
    description: NotRequired[str]
