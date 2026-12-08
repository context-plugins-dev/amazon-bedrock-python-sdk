from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tool import Tool, ToolDict
from .tool_choice import ToolChoice, ToolChoiceDict


class ToolConfiguration(SdkBaseModel):
    tools: list[Tool]
    """An array of tools that you want to pass to a model."""

    tool_choice: Optional[ToolChoice] = Field(default=UNSET, alias="toolChoice")
    """Exactly one member is set."""


class ToolConfigurationDict(TypedDict):
    tools: list[ToolDict]
    tool_choice: NotRequired[ToolChoiceDict]
