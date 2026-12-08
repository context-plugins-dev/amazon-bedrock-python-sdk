from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopRuntimeSessionResponse(SdkBaseModel):
    runtime_session_id: Optional[str] = Field(default=UNSET, alias="runtimeSessionId")
    """The ID of the session that you requested to stop."""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """The status code of the request to stop the session."""


class StopRuntimeSessionResponseDict(TypedDict):
    runtime_session_id: NotRequired[str]
    status_code: NotRequired[int]
