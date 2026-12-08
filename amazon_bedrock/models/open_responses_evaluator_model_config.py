from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reasoning_configuration import ReasoningConfiguration, ReasoningConfigurationDict


class OpenResponsesEvaluatorModelConfig(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The identifier of the model to use for evaluation."""

    max_output_tokens: Optional[int] = Field(default=UNSET, alias="maxOutputTokens")
    """The maximum number of tokens to generate in the model response, including visible output and reasoning tokens."""

    temperature: Optional[float] = UNSET
    """The temperature value that controls randomness in the model's responses. Lower values produce more deterministic
    outputs."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """The top-p sampling parameter that controls the diversity of the model's responses by limiting the cumulative
    probability of token choices."""

    reasoning: Optional[ReasoningConfiguration] = UNSET


class OpenResponsesEvaluatorModelConfigDict(TypedDict):
    model_id: str
    max_output_tokens: NotRequired[int]
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    reasoning: NotRequired[ReasoningConfigurationDict]
