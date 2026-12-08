from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .authorizing_claim_match_value_type import AuthorizingClaimMatchValueType, AuthorizingClaimMatchValueTypeDict
from .enums.inbound_token_claim_value_type import InboundTokenClaimValueTypeOrStr


class CustomClaimValidationType(SdkBaseModel):
    inbound_token_claim_name: str = Field(alias="inboundTokenClaimName")
    """The name of the custom claim field to check."""

    inbound_token_claim_value_type: InboundTokenClaimValueTypeOrStr = Field(alias="inboundTokenClaimValueType")
    """The data type of the claim value to check for. Use STRING if you want to find an exact match to a string you
    define. Use STRING_ARRAY if you want to fnd a match to at least one value in an array you define."""

    authorizing_claim_match_value: AuthorizingClaimMatchValueType = Field(alias="authorizingClaimMatchValue")


class CustomClaimValidationTypeDict(TypedDict):
    inbound_token_claim_name: str
    inbound_token_claim_value_type: InboundTokenClaimValueTypeOrStr
    authorizing_claim_match_value: AuthorizingClaimMatchValueTypeDict
