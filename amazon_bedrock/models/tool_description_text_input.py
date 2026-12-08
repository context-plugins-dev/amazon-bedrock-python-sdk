from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tool_description_input import ToolDescriptionInput, ToolDescriptionInputDict


class ToolDescriptionTextInput(SdkBaseModel):
    tools: list[ToolDescriptionInput]
    """The list of tool descriptions to optimize."""


class ToolDescriptionTextInputDict(TypedDict):
    tools: list[ToolDescriptionInputDict]
