from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.task_status import TaskStatusOrStr


class ToolResultStructuredContent(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The identifier of the task that produced the result."""

    task_status: Optional[TaskStatusOrStr] = Field(default=UNSET, alias="taskStatus")
    """The status of the task that produced the result."""

    stdout: Optional[str] = UNSET
    """The standard output from the tool execution."""

    stderr: Optional[str] = UNSET
    """The standard error output from the tool execution."""

    exit_code: Optional[int] = Field(default=UNSET, alias="exitCode")
    """The exit code from the tool execution."""

    execution_time: Optional[float] = Field(default=UNSET, alias="executionTime")
    """The execution time of the tool operation in milliseconds."""


class ToolResultStructuredContentDict(TypedDict):
    task_id: NotRequired[str]
    task_status: NotRequired[TaskStatusOrStr]
    stdout: NotRequired[str]
    stderr: NotRequired[str]
    exit_code: NotRequired[int]
    execution_time: NotRequired[float]
