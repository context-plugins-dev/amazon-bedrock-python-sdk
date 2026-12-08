from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlInferenceConfiguration(SdkBaseModel):
    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum number of tokens to generate in the model response during evaluation."""

    temperature: Optional[float] = UNSET
    """The temperature value that controls randomness in the model's responses. Lower values produce more deterministic
    outputs."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """The top-p sampling parameter that controls the diversity of the model's responses by limiting the cumulative
    probability of token choices."""

    stop_sequences: Optional[list[str]] = Field(default=UNSET, alias="stopSequences")
    """The list of sequences that will cause the model to stop generating tokens when encountered."""


class BedrockAgentcoreControlInferenceConfigurationDict(TypedDict):
    max_tokens: NotRequired[int]
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    stop_sequences: NotRequired[list[str]]
