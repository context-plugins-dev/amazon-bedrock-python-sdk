from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .amount import Amount, AmountDict


class SessionLimits(SdkBaseModel):
    max_spend_amount: Amount = Field(alias="maxSpendAmount")


class SessionLimitsDict(TypedDict):
    max_spend_amount: AmountDict
