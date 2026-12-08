from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ToolInputSchema(SdkBaseModel):
    """Exactly one member is set."""

    json_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="json")
    """The JSON schema for the tool. For more information, see JSON Schema Reference."""


class ToolInputSchemaDict(TypedDict):
    json_value: NotRequired[dict[str, Any]]
