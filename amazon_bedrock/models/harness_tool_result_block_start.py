from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_success import StatusSuccessOrStr


class HarnessToolResultBlockStart(SdkBaseModel):
    tool_use_id: str = Field(alias="toolUseId")
    """The tool use ID that this result corresponds to."""

    status: Optional[StatusSuccessOrStr] = UNSET
    """The status of the tool execution."""


class HarnessToolResultBlockStartDict(TypedDict):
    tool_use_id: str
    status: NotRequired[StatusSuccessOrStr]
