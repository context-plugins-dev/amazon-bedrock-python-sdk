from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .foundation_model_details import FoundationModelDetails, FoundationModelDetailsDict


class GetFoundationModelResponse(SdkBaseModel):
    model_details: Optional[FoundationModelDetails] = Field(default=UNSET, alias="modelDetails")


class GetFoundationModelResponseDict(TypedDict):
    model_details: NotRequired[FoundationModelDetailsDict]
