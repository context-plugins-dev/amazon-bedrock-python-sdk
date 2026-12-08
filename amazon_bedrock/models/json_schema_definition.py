from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JsonSchemaDefinition(SdkBaseModel):
    schema_value: str = Field(alias="schema")
    """The JSON schema to constrain the model's output. For more information, see JSON Schema Reference."""

    name: Optional[str] = UNSET
    """The name of the JSON schema."""

    description: Optional[str] = UNSET
    """A description of the JSON schema."""


class JsonSchemaDefinitionDict(TypedDict):
    schema_value: str
    name: NotRequired[str]
    description: NotRequired[str]
