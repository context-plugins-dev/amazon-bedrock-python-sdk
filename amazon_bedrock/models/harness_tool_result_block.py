from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_success import StatusSuccessOrStr
from .enums.type_harness_tool_result_block import TypeHarnessToolResultBlockOrStr
from .harness_tool_result_content_block import HarnessToolResultContentBlock, HarnessToolResultContentBlockDict


class HarnessToolResultBlock(SdkBaseModel):
    tool_use_id: str = Field(alias="toolUseId")
    """The tool use ID that this result corresponds to."""

    content: list[HarnessToolResultContentBlock]
    """The content of the tool result."""

    status: Optional[StatusSuccessOrStr] = UNSET
    """The status of the tool execution."""

    type_: Optional[TypeHarnessToolResultBlockOrStr] = Field(default=UNSET, alias="type")
    """The type of tool use that produced this result."""


class HarnessToolResultBlockDict(TypedDict):
    tool_use_id: str
    content: list[HarnessToolResultContentBlockDict]
    status: NotRequired[StatusSuccessOrStr]
    type_: NotRequired[TypeHarnessToolResultBlockOrStr]
