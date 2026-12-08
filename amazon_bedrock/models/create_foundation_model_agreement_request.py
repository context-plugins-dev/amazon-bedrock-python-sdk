from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFoundationModelAgreementRequest(SdkBaseModel):
    offer_token: str = Field(alias="offerToken")
    """An offer token encapsulates the information for an offer."""

    model_id: str = Field(alias="modelId")
    """Model Id of the model for the access request."""


class CreateFoundationModelAgreementRequestDict(TypedDict):
    offer_token: str
    model_id: str
