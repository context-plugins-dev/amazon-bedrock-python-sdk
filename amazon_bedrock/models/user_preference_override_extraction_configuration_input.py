from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserPreferenceOverrideExtractionConfigurationInput(SdkBaseModel):
    append_to_prompt: str = Field(alias="appendToPrompt")
    """The text to append to the prompt for user preference extraction."""

    model_id: str = Field(alias="modelId")
    """The model ID to use for user preference extraction."""


class UserPreferenceOverrideExtractionConfigurationInputDict(TypedDict):
    append_to_prompt: str
    model_id: str
