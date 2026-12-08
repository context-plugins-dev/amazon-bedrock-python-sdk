from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PayloadPart(SdkBaseModel):
    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """Base64-encoded bytes of payload data."""


class PayloadPartDict(TypedDict):
    bytes_: NotRequired[str]
