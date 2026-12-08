from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EpisodicConsolidationOverride(SdkBaseModel):
    append_to_prompt: str = Field(alias="appendToPrompt")
    """The text appended to the prompt for the consolidation step of the episodic memory strategy."""

    model_id: str = Field(alias="modelId")
    """The model ID used for the consolidation step of the episodic memory strategy."""


class EpisodicConsolidationOverrideDict(TypedDict):
    append_to_prompt: str
    model_id: str
