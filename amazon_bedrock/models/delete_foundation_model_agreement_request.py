from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFoundationModelAgreementRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """Model Id of the model access to delete."""


class DeleteFoundationModelAgreementRequestDict(TypedDict):
    model_id: str
