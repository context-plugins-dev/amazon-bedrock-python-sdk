from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HarnessInlineFunctionConfig(SdkBaseModel):
    description: str
    """Description of what the tool does, provided to the model."""

    input_schema: dict[str, Any] = Field(alias="inputSchema")
    """JSON Schema describing the tool's input parameters."""


class HarnessInlineFunctionConfigDict(TypedDict):
    description: str
    input_schema: dict[str, Any]
