from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language_tool_arguments import LanguageToolArgumentsOrStr
from .enums.runtime import RuntimeOrStr
from .input_content_block import InputContentBlock, InputContentBlockDict


class ToolArguments(SdkBaseModel):
    code: Optional[str] = UNSET
    """The code to execute in a code interpreter session. This is the source code in the specified programming language
    that will be executed by the code interpreter."""

    language: Optional[LanguageToolArgumentsOrStr] = UNSET
    """The programming language of the code to execute. This tells the code interpreter which language runtime to use
    for execution."""

    clear_context: Optional[bool] = Field(default=UNSET, alias="clearContext")
    """Whether to clear the context for the tool."""

    command: Optional[str] = UNSET
    """The command to execute with the tool."""

    path: Optional[str] = UNSET
    """The path for the tool operation."""

    paths: Optional[list[str]] = UNSET
    """The paths for the tool operation."""

    content: Optional[list[InputContentBlock]] = UNSET
    """The content for the tool operation."""

    directory_path: Optional[str] = Field(default=UNSET, alias="directoryPath")
    """The directory path for the tool operation."""

    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The identifier of the task for the tool operation."""

    runtime: Optional[RuntimeOrStr] = UNSET
    """The runtime environment to use for code execution. If not specified, defaults to deno for JavaScript and
    TypeScript."""


class ToolArgumentsDict(TypedDict):
    code: NotRequired[str]
    language: NotRequired[LanguageToolArgumentsOrStr]
    clear_context: NotRequired[bool]
    command: NotRequired[str]
    path: NotRequired[str]
    paths: NotRequired[list[str]]
    content: NotRequired[list[InputContentBlockDict]]
    directory_path: NotRequired[str]
    task_id: NotRequired[str]
    runtime: NotRequired[RuntimeOrStr]
