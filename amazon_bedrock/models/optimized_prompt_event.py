from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .optimized_prompt import OptimizedPrompt, OptimizedPromptDict


class OptimizedPromptEvent(SdkBaseModel):
    optimized_prompt: Optional[OptimizedPrompt] = Field(default=UNSET, alias="optimizedPrompt")
    """Exactly one member is set."""


class OptimizedPromptEventDict(TypedDict):
    optimized_prompt: NotRequired[OptimizedPromptDict]
