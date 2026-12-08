from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvokeModelTokensRequest(SdkBaseModel):
    body: str
    """The request body to count tokens for, formatted according to the model's expected input format. To learn about
    the input format for different models, see Model inference parameters and responses."""


class InvokeModelTokensRequestDict(TypedDict):
    body: str
