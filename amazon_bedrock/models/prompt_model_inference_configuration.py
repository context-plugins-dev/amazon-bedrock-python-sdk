from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PromptModelInferenceConfiguration(SdkBaseModel):
    temperature: Optional[float] = UNSET
    """Controls the randomness of the response. Choose a lower value for more predictable outputs and a higher value for
    more surprising outputs."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """The percentage of most-likely candidates that the model considers for the next token."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum number of tokens to return in the response."""

    stop_sequences: Optional[list[str]] = Field(default=UNSET, alias="stopSequences")
    """A list of strings that define sequences after which the model will stop generating."""


class PromptModelInferenceConfigurationDict(TypedDict):
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    max_tokens: NotRequired[int]
    stop_sequences: NotRequired[list[str]]
