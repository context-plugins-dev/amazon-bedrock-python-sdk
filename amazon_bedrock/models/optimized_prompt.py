from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .text_prompt import TextPrompt, TextPromptDict


class OptimizedPrompt(SdkBaseModel):
    """Exactly one member is set."""

    text_prompt: Optional[TextPrompt] = Field(default=UNSET, alias="textPrompt")


class OptimizedPromptDict(TypedDict):
    text_prompt: NotRequired[TextPromptDict]
