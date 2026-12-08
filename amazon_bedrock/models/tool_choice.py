from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .specific_tool_choice import SpecificToolChoice, SpecificToolChoiceDict


class ToolChoice(SdkBaseModel):
    """Exactly one member is set."""

    auto: Optional[dict[str, Any]] = UNSET
    any: Optional[dict[str, Any]] = UNSET
    tool: Optional[SpecificToolChoice] = UNSET


class ToolChoiceDict(TypedDict):
    auto: NotRequired[dict[str, Any]]
    any: NotRequired[dict[str, Any]]
    tool: NotRequired[SpecificToolChoiceDict]
