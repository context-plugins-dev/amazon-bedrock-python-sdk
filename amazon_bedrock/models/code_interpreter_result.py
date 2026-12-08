from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_content_block import BedrockAgentcoreContentBlock, BedrockAgentcoreContentBlockDict
from .tool_result_structured_content import ToolResultStructuredContent, ToolResultStructuredContentDict


class CodeInterpreterResult(SdkBaseModel):
    content: list[BedrockAgentcoreContentBlock]
    """The textual content of the execution result. This includes standard output from the code execution, such as print
    statements, console output, and text representations of results."""

    structured_content: Optional[ToolResultStructuredContent] = Field(default=UNSET, alias="structuredContent")
    is_error: Optional[bool] = Field(default=UNSET, alias="isError")
    """Indicates whether the result represents an error. If true, the content contains error messages or exception
    information. If false, the content contains successful execution results."""


class CodeInterpreterResultDict(TypedDict):
    content: list[BedrockAgentcoreContentBlockDict]
    structured_content: NotRequired[ToolResultStructuredContentDict]
    is_error: NotRequired[bool]
