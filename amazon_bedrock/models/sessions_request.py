from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionsRequest(SdkBaseModel):
    session_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="sessionMetadata")
    """A map of key-value pairs containing attributes to be persisted across the session. For example, the user's ID,
    their language preference, and the type of device they are using."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key to use to encrypt the session data. The user or role creating the
    session must have permission to use the key. For more information, see Amazon Bedrock session encryption."""

    tags: Optional[dict[str, str]] = UNSET
    """Specify the key-value pairs for the tags that you want to attach to the session."""


class SessionsRequestDict(TypedDict):
    session_metadata: NotRequired[dict[str, str]]
    encryption_key_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
