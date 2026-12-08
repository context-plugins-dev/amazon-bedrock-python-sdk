from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tool_reference import ToolReference, ToolReferenceDict


class ToolAdditionBlock(SdkBaseModel):
    tool: ToolReference


class ToolAdditionBlockDict(TypedDict):
    tool: ToolReferenceDict
