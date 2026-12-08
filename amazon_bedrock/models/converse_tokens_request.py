from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_amazon_bedrock_operations_api import (
    MessageAmazonBedrockOperationsApi,
    MessageAmazonBedrockOperationsApiDict,
)
from .system_content_block import SystemContentBlock, SystemContentBlockDict
from .tool_configuration import ToolConfiguration, ToolConfigurationDict


class ConverseTokensRequest(SdkBaseModel):
    messages: Optional[list[MessageAmazonBedrockOperationsApi]] = UNSET
    """An array of messages to count tokens for."""

    system: Optional[list[SystemContentBlock]] = UNSET
    """The system content blocks to count tokens for. System content provides instructions or context to the model about
    how it should behave or respond. The token count will include any system content provided."""

    tool_config: Optional[ToolConfiguration] = Field(default=UNSET, alias="toolConfig")
    additional_model_request_fields: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """The additionalModelRequestFields of Converse input request to count tokens for. Use this field when you want to
    pass additional parameters that the model supports."""


class ConverseTokensRequestDict(TypedDict):
    messages: NotRequired[list[MessageAmazonBedrockOperationsApiDict]]
    system: NotRequired[list[SystemContentBlockDict]]
    tool_config: NotRequired[ToolConfigurationDict]
    additional_model_request_fields: NotRequired[dict[str, Any]]
