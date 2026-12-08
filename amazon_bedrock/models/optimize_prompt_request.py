from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .input_prompt import InputPrompt, InputPromptDict


class OptimizePromptRequest(SdkBaseModel):
    input: InputPrompt
    """Exactly one member is set."""

    target_model_id: str = Field(alias="targetModelId")
    """The unique identifier of the model that you want to optimize the prompt for."""


class OptimizePromptRequestDict(TypedDict):
    input: InputPromptDict
    target_model_id: str
