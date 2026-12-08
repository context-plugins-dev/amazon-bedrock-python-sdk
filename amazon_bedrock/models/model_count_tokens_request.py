from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .count_tokens_input import CountTokensInput, CountTokensInputDict


class ModelCountTokensRequest(SdkBaseModel):
    input: CountTokensInput
    """Exactly one member is set."""


class ModelCountTokensRequestDict(TypedDict):
    input: CountTokensInputDict
