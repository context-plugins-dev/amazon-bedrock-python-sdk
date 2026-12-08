from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_tool_result_block_start import StatusToolResultBlockStartOrStr


class ToolResultBlockStart(SdkBaseModel):
    tool_use_id: str = Field(alias="toolUseId")
    """The ID of the tool that was used to generate this tool result block."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type for the tool that was used to generate this tool result block."""

    status: Optional[StatusToolResultBlockStartOrStr] = UNSET
    """The status of the tool result block."""


class ToolResultBlockStartDict(TypedDict):
    tool_use_id: str
    type_: NotRequired[str]
    status: NotRequired[StatusToolResultBlockStartOrStr]
