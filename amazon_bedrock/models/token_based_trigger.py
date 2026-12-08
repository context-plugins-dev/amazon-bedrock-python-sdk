from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TokenBasedTrigger(SdkBaseModel):
    token_count: Optional[int] = Field(default=UNSET, alias="tokenCount")
    """Number of tokens that trigger memory processing."""


class TokenBasedTriggerDict(TypedDict):
    token_count: NotRequired[int]
