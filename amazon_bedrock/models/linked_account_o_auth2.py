from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .o_auth2_authentication import OAuth2Authentication, OAuth2AuthenticationDict


class LinkedAccountOAuth2(SdkBaseModel):
    """Exactly one member is set."""

    google: Optional[OAuth2Authentication] = UNSET
    apple: Optional[OAuth2Authentication] = UNSET
    x: Optional[OAuth2Authentication] = UNSET
    telegram: Optional[OAuth2Authentication] = UNSET
    github: Optional[OAuth2Authentication] = UNSET


class LinkedAccountOAuth2Dict(TypedDict):
    google: NotRequired[OAuth2AuthenticationDict]
    apple: NotRequired[OAuth2AuthenticationDict]
    x: NotRequired[OAuth2AuthenticationDict]
    telegram: NotRequired[OAuth2AuthenticationDict]
    github: NotRequired[OAuth2AuthenticationDict]
