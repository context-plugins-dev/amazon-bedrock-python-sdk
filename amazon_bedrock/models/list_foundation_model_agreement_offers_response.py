from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .offer import Offer, OfferDict


class ListFoundationModelAgreementOffersResponse(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """Model Id of the foundation model."""

    offers: list[Offer]
    """List of the offers associated with the specified model."""


class ListFoundationModelAgreementOffersResponseDict(TypedDict):
    model_id: str
    offers: list[OfferDict]
