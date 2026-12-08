from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CountTokensResponse(SdkBaseModel):
    input_tokens: int = Field(alias="inputTokens")
    """The number of tokens in the provided input according to the specified model's tokenization rules. This count
    represents the number of input tokens that would be processed if the same input were sent to the model in an
    inference request. Use this value to estimate costs and ensure your inputs stay within model token limits."""


class CountTokensResponseDict(TypedDict):
    input_tokens: int
