from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionConfiguration(SdkBaseModel):
    session_timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="sessionTimeoutInSeconds")
    """The session timeout in seconds. After this timeout, the session expires and subsequent requests to this session
    will receive an error. The minimum value is 900 seconds (15 minutes), the maximum value is 28800 seconds (8 hours),
    and the default value is 3600 seconds (1 hour)."""


class SessionConfigurationDict(TypedDict):
    session_timeout_in_seconds: NotRequired[int]
