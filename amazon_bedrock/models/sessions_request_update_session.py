from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionsRequestUpdateSession(SdkBaseModel):
    session_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="sessionMetadata")
    """A map of key-value pairs containing attributes to be persisted across the session. For example the user's ID,
    their language preference, and the type of device they are using."""


class SessionsRequestUpdateSessionDict(TypedDict):
    session_metadata: NotRequired[dict[str, str]]
