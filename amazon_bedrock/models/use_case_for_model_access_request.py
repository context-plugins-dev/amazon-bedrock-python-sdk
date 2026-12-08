from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UseCaseForModelAccessRequest(SdkBaseModel):
    form_data: str = Field(alias="formData")
    """Put customer profile Request."""


class UseCaseForModelAccessRequestDict(TypedDict):
    form_data: str
