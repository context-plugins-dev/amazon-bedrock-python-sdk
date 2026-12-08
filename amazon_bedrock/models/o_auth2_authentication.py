from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OAuth2Authentication(SdkBaseModel):
    sub: str
    """The subject (sub) claim from the OAuth2 provider. Uniquely identifies the user at the provider."""

    email_address: Optional[str] = Field(default=UNSET, alias="emailAddress")
    """The email address from the OAuth2 provider."""

    name: Optional[str] = UNSET
    """The user's name from the OAuth2 provider."""

    username: Optional[str] = UNSET
    """The username from the OAuth2 provider."""


class OAuth2AuthenticationDict(TypedDict):
    sub: str
    email_address: NotRequired[str]
    name: NotRequired[str]
    username: NotRequired[str]
