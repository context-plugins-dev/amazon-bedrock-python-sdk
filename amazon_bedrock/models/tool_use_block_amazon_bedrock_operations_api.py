from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_tool_use_block import TypeToolUseBlockOrStr


class ToolUseBlockAmazonBedrockOperationsApi(SdkBaseModel):
    tool_use_id: str = Field(alias="toolUseId")
    """The ID for the tool request."""

    name: str
    """The name of the tool that the model wants to use."""

    input: dict[str, Any]
    """The input to pass to the tool."""

    type_: Optional[TypeToolUseBlockOrStr] = Field(default=UNSET, alias="type")
    """The type for the tool request."""


class ToolUseBlockAmazonBedrockOperationsApiDict(TypedDict):
    tool_use_id: str
    name: str
    input: dict[str, Any]
    type_: NotRequired[TypeToolUseBlockOrStr]
