from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TextPrompt(SdkBaseModel):
    text: str
    """The text in the text prompt to optimize."""


class TextPromptDict(TypedDict):
    text: str
