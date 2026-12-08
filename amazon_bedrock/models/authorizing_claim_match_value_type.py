from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .claim_match_value_type import ClaimMatchValueType, ClaimMatchValueTypeDict
from .enums.claim_match_operator import ClaimMatchOperatorOrStr


class AuthorizingClaimMatchValueType(SdkBaseModel):
    claim_match_value: ClaimMatchValueType = Field(alias="claimMatchValue")
    """Exactly one member is set."""

    claim_match_operator: ClaimMatchOperatorOrStr = Field(alias="claimMatchOperator")
    """Defines the relationship between the claim field value and the value or values you're matching for."""


class AuthorizingClaimMatchValueTypeDict(TypedDict):
    claim_match_value: ClaimMatchValueTypeDict
    claim_match_operator: ClaimMatchOperatorOrStr
