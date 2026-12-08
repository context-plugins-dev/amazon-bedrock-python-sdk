from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .o_auth2_authorization_data import OAuth2AuthorizationData, OAuth2AuthorizationDataDict


class AuthorizationData(SdkBaseModel):
    """Exactly one member is set."""

    oauth2: Optional[OAuth2AuthorizationData] = UNSET


class AuthorizationDataDict(TypedDict):
    oauth2: NotRequired[OAuth2AuthorizationDataDict]
