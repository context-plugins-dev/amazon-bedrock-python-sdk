from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserPreferenceOverrideConsolidationConfigurationInput(SdkBaseModel):
    append_to_prompt: str = Field(alias="appendToPrompt")
    """The text to append to the prompt for user preference consolidation."""

    model_id: str = Field(alias="modelId")
    """The model ID to use for user preference consolidation."""


class UserPreferenceOverrideConsolidationConfigurationInputDict(TypedDict):
    append_to_prompt: str
    model_id: str
