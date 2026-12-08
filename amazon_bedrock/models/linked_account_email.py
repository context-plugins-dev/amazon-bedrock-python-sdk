from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LinkedAccountEmail(SdkBaseModel):
    email_address: str = Field(alias="emailAddress")
    """The email address used for the linked account. Must be a valid email format."""


class LinkedAccountEmailDict(TypedDict):
    email_address: str
