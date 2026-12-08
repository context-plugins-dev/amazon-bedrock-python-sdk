from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_converse_api import StatusAmazonBedrockConverseApiOrStr
from .tool_result_content_block import ToolResultContentBlock, ToolResultContentBlockDict


class ToolResultBlock(SdkBaseModel):
    tool_use_id: str = Field(alias="toolUseId")
    """The ID of the tool request that this is the result for."""

    content: list[ToolResultContentBlock]
    """The content for tool result content block."""

    status: Optional[StatusAmazonBedrockConverseApiOrStr] = UNSET
    """The status for the tool result content block. This field is only supported by Amazon Nova and Anthropic Claude 3
    and 4 models."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type for the tool result content block."""


class ToolResultBlockDict(TypedDict):
    tool_use_id: str
    content: list[ToolResultContentBlockDict]
    status: NotRequired[StatusAmazonBedrockConverseApiOrStr]
    type_: NotRequired[str]
