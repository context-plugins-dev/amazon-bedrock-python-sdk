from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tool_reference import ToolReference, ToolReferenceDict


class ToolRemovalBlock(SdkBaseModel):
    tool: ToolReference


class ToolRemovalBlockDict(TypedDict):
    tool: ToolReferenceDict
