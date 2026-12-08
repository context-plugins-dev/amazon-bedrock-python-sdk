from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_identifier import UserIdentifier, UserIdentifierDict


class IdentitiesCompleteResourceTokenAuthRequest(SdkBaseModel):
    user_identifier: UserIdentifier = Field(alias="userIdentifier")
    """Exactly one member is set."""

    session_uri: str = Field(alias="sessionUri")
    """Unique identifier for the user's authentication session for retrieving OAuth2 tokens. This ID tracks the
    authorization flow state across multiple requests and responses during the OAuth2 authentication process."""


class IdentitiesCompleteResourceTokenAuthRequestDict(TypedDict):
    user_identifier: UserIdentifierDict
    session_uri: str
