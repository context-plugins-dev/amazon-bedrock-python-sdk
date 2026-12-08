from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.session_status_update_session_response import SessionStatusUpdateSessionResponseOrStr


class UpdateSessionResponse(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session you updated."""

    session_arn: str = Field(alias="sessionArn")
    """The Amazon Resource Name (ARN) of the session that was updated."""

    session_status: SessionStatusUpdateSessionResponseOrStr = Field(alias="sessionStatus")
    """The status of the session you updated."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp for when the session was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp for when the session was last modified."""


class UpdateSessionResponseDict(TypedDict):
    session_id: str
    session_arn: str
    session_status: SessionStatusUpdateSessionResponseOrStr
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
