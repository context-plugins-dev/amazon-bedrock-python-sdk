from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .amount import Amount, AmountDict


class AvailableLimits(SdkBaseModel):
    available_spend_amount: Optional[Amount] = Field(default=UNSET, alias="availableSpendAmount")
    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the available limits were last updated."""


class AvailableLimitsDict(TypedDict):
    available_spend_amount: NotRequired[AmountDict]
    updated_at: NotRequired[RFC3339DateTime]
