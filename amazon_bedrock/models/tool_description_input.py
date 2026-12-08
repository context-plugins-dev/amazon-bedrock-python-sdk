from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tool_description_config import ToolDescriptionConfig, ToolDescriptionConfigDict


class ToolDescriptionInput(SdkBaseModel):
    tool_name: str = Field(alias="toolName")
    """The name of the tool."""

    tool_description: ToolDescriptionConfig = Field(alias="toolDescription")
    """Exactly one member is set."""


class ToolDescriptionInputDict(TypedDict):
    tool_name: str
    tool_description: ToolDescriptionConfigDict
