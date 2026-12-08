from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_service_tier import TypeServiceTierOrStr


class ServiceTier(SdkBaseModel):
    type_: TypeServiceTierOrStr = Field(alias="type")
    """Specifies the processing tier type used for serving the request."""


class ServiceTierDict(TypedDict):
    type_: TypeServiceTierOrStr
