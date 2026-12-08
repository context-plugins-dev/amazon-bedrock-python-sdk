from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EpisodicOverrideConsolidationConfigurationInput(SdkBaseModel):
    append_to_prompt: str = Field(alias="appendToPrompt")
    """The text to append to the prompt for the consolidation step of the episodic memory strategy."""

    model_id: str = Field(alias="modelId")
    """The model ID to use for the consolidation step of the episodic memory strategy."""


class EpisodicOverrideConsolidationConfigurationInputDict(TypedDict):
    append_to_prompt: str
    model_id: str
