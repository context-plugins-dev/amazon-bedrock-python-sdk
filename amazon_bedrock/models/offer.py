from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .term_details import TermDetails, TermDetailsDict


class Offer(SdkBaseModel):
    offer_id: Optional[str] = Field(default=UNSET, alias="offerId")
    """Offer Id for a model offer."""

    offer_token: str = Field(alias="offerToken")
    """Offer token."""

    term_details: TermDetails = Field(alias="termDetails")


class OfferDict(TypedDict):
    offer_id: NotRequired[str]
    offer_token: str
    term_details: TermDetailsDict
