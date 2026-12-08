from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .converse_tokens_request import ConverseTokensRequest, ConverseTokensRequestDict
from .invoke_model_tokens_request import InvokeModelTokensRequest, InvokeModelTokensRequestDict


class CountTokensInput(SdkBaseModel):
    """Exactly one member is set."""

    invoke_model: Optional[InvokeModelTokensRequest] = Field(default=UNSET, alias="invokeModel")
    converse: Optional[ConverseTokensRequest] = UNSET


class CountTokensInputDict(TypedDict):
    invoke_model: NotRequired[InvokeModelTokensRequestDict]
    converse: NotRequired[ConverseTokensRequestDict]
