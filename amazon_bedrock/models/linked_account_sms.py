from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LinkedAccountSms(SdkBaseModel):
    phone_number: str = Field(alias="phoneNumber")
    """The phone number in E.164 format (e.g., +1234567890)."""


class LinkedAccountSmsDict(TypedDict):
    phone_number: str
