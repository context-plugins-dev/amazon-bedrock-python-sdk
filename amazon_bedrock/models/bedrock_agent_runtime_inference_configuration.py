from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentRuntimeInferenceConfiguration(SdkBaseModel):
    temperature: Optional[float] = UNSET
    """The likelihood of the model selecting higher-probability options while generating a response. A lower value makes
    the model more likely to choose higher-probability options, while a higher value makes the model more likely to
    choose lower-probability options."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """While generating a response, the model determines the probability of the following token at each point of
    generation. The value that you set for Top P determines the number of most-likely candidates from which the model
    chooses the next token in the sequence. For example, if you set topP to 0.8, the model only selects the next token
    from the top 80% of the probability distribution of next tokens."""

    top_k: Optional[int] = Field(default=UNSET, alias="topK")
    """While generating a response, the model determines the probability of the following token at each point of
    generation. The value that you set for topK is the number of most-likely candidates from which the model chooses the
    next token in the sequence. For example, if you set topK to 50, the model selects the next token from among the top
    50 most likely choices."""

    maximum_length: Optional[int] = Field(default=UNSET, alias="maximumLength")
    """The maximum number of tokens allowed in the generated response."""

    stop_sequences: Optional[list[str]] = Field(default=UNSET, alias="stopSequences")
    """A list of stop sequences. A stop sequence is a sequence of characters that causes the model to stop generating
    the response."""


class BedrockAgentRuntimeInferenceConfigurationDict(TypedDict):
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    top_k: NotRequired[int]
    maximum_length: NotRequired[int]
    stop_sequences: NotRequired[list[str]]
