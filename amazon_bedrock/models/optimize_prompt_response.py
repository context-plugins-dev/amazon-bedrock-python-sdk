from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .optimized_prompt_stream import OptimizedPromptStream, OptimizedPromptStreamDict


class OptimizePromptResponse(SdkBaseModel):
    optimized_prompt: OptimizedPromptStream = Field(alias="optimizedPrompt")
    """Exactly one member is set."""


class OptimizePromptResponseDict(TypedDict):
    optimized_prompt: OptimizedPromptStreamDict
