from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentToolInputSchema(SdkBaseModel):
    """Exactly one member is set."""

    json_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="json")
    """A JSON object defining the input schema for the tool."""


class BedrockAgentToolInputSchemaDict(TypedDict):
    json_value: NotRequired[dict[str, Any]]
