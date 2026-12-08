from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetUseCaseForModelAccessResponse(SdkBaseModel):
    form_data: str = Field(alias="formData")
    """Get customer profile Response."""


class GetUseCaseForModelAccessResponseDict(TypedDict):
    form_data: str
