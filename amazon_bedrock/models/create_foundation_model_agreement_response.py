from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFoundationModelAgreementResponse(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """Model Id of the model for the access request."""


class CreateFoundationModelAgreementResponseDict(TypedDict):
    model_id: str
