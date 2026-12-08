from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.session_status_amazon_bedrock_sessions_api import SessionStatusAmazonBedrockSessionsApiOrStr


class CreateSessionResponse(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier for the session."""

    session_arn: str = Field(alias="sessionArn")
    """The Amazon Resource Name (ARN) of the created session."""

    session_status: SessionStatusAmazonBedrockSessionsApiOrStr = Field(alias="sessionStatus")
    """The current status of the session."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp for when the session was created."""


class CreateSessionResponseDict(TypedDict):
    session_id: str
    session_arn: str
    session_status: SessionStatusAmazonBedrockSessionsApiOrStr
    created_at: RFC3339DateTime
