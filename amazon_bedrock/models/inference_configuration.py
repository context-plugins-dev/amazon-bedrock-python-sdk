from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InferenceConfiguration(SdkBaseModel):
    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum number of tokens to allow in the generated response. The default value is the maximum allowed value
    for the model that you are using."""

    temperature: Optional[float] = UNSET
    """The likelihood of the model selecting higher-probability options while generating a response. A lower value makes
    the model more likely to choose higher-probability options, while a higher value makes the model more likely to
    choose lower-probability options."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """The percentage of most-likely candidates that the model considers for the next token. For example, if you choose
    a value of 0.8 for topP, the model selects from the top 80% of the probability distribution of tokens that could be
    next in the sequence."""

    stop_sequences: Optional[list[str]] = Field(default=UNSET, alias="stopSequences")
    """A list of stop sequences. A stop sequence is a sequence of characters that causes the model to stop generating
    the response."""


class InferenceConfigurationDict(TypedDict):
    max_tokens: NotRequired[int]
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    stop_sequences: NotRequired[list[str]]
