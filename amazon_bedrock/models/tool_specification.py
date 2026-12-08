from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tool_input_schema import ToolInputSchema, ToolInputSchemaDict


class ToolSpecification(SdkBaseModel):
    name: str
    """The name for the tool."""

    description: Optional[str] = UNSET
    """The description for the tool."""

    input_schema: ToolInputSchema = Field(alias="inputSchema")
    """Exactly one member is set."""

    strict: Optional[bool] = UNSET
    """Flag to enable structured output enforcement on a tool usage response."""


class ToolSpecificationDict(TypedDict):
    name: str
    description: NotRequired[str]
    input_schema: ToolInputSchemaDict
    strict: NotRequired[bool]
