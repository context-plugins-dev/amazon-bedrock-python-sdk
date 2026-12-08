from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EpisodicOverrideExtractionConfigurationInput(SdkBaseModel):
    append_to_prompt: str = Field(alias="appendToPrompt")
    """The text to append to the prompt for the extraction step of the episodic memory strategy."""

    model_id: str = Field(alias="modelId")
    """The model ID to use for the extraction step of the episodic memory strategy."""


class EpisodicOverrideExtractionConfigurationInputDict(TypedDict):
    append_to_prompt: str
    model_id: str
