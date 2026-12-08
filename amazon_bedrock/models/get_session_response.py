from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.session_status_amazon_bedrock_sessions_api import SessionStatusAmazonBedrockSessionsApiOrStr


class GetSessionResponse(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier for the session in UUID format."""

    session_arn: str = Field(alias="sessionArn")
    """The Amazon Resource Name (ARN) of the session."""

    session_status: SessionStatusAmazonBedrockSessionsApiOrStr = Field(alias="sessionStatus")
    """The current status of the session."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp for when the session was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp for when the session was last modified."""

    session_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="sessionMetadata")
    """A map of key-value pairs containing attributes persisted across the session."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the Key Management Service key used to encrypt the session data. For more
    information, see Amazon Bedrock session encryption."""


class GetSessionResponseDict(TypedDict):
    session_id: str
    session_arn: str
    session_status: SessionStatusAmazonBedrockSessionsApiOrStr
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    session_metadata: NotRequired[dict[str, str]]
    encryption_key_arn: NotRequired[str]
