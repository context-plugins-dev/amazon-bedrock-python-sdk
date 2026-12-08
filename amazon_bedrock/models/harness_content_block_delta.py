from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_reasoning_content_block_delta import (
    HarnessReasoningContentBlockDelta,
    HarnessReasoningContentBlockDeltaDict,
)
from .harness_tool_result_block_delta import HarnessToolResultBlockDelta, HarnessToolResultBlockDeltaDict
from .harness_tool_result_metadata_block_delta import (
    HarnessToolResultMetadataBlockDelta,
    HarnessToolResultMetadataBlockDeltaDict,
)
from .harness_tool_use_block_delta import HarnessToolUseBlockDelta, HarnessToolUseBlockDeltaDict


class HarnessContentBlockDelta(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """A text delta."""

    tool_use: Optional[HarnessToolUseBlockDelta] = Field(default=UNSET, alias="toolUse")
    tool_result: Optional[list[HarnessToolResultBlockDelta]] = Field(default=UNSET, alias="toolResult")
    """A tool result delta."""

    reasoning_content: Optional[HarnessReasoningContentBlockDelta] = Field(default=UNSET, alias="reasoningContent")
    """Exactly one member is set."""

    tool_result_metadata: Optional[HarnessToolResultMetadataBlockDelta] = Field(
        default=UNSET, alias="toolResultMetadata"
    )


class HarnessContentBlockDeltaDict(TypedDict):
    text: NotRequired[str]
    tool_use: NotRequired[HarnessToolUseBlockDeltaDict]
    tool_result: NotRequired[list[HarnessToolResultBlockDeltaDict]]
    reasoning_content: NotRequired[HarnessReasoningContentBlockDeltaDict]
    tool_result_metadata: NotRequired[HarnessToolResultMetadataBlockDeltaDict]
