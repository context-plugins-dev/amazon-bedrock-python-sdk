from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ModelEntry(SdkBaseModel):
    model: str
    """The model ID or glob pattern that identifies the model (for example, anthropic.claude-opus-* or
    openai.gpt-oss-*)."""


class ModelEntryDict(TypedDict):
    model: str
