from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationExpectedTrajectory(SdkBaseModel):
    tool_names: Optional[list[str]] = Field(default=UNSET, alias="toolNames")
    """The list of tool names representing the expected tool call sequence."""


class EvaluationExpectedTrajectoryDict(TypedDict):
    tool_names: NotRequired[list[str]]
