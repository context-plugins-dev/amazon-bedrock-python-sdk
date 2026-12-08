from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SemanticOverrideConsolidationConfigurationInput(SdkBaseModel):
    append_to_prompt: str = Field(alias="appendToPrompt")
    """The text to append to the prompt for semantic consolidation."""

    model_id: str = Field(alias="modelId")
    """The model ID to use for semantic consolidation."""


class SemanticOverrideConsolidationConfigurationInputDict(TypedDict):
    append_to_prompt: str
    model_id: str
