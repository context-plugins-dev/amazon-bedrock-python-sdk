from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_terminated import StatusTerminatedOrStr


class CodeInterpreterSessionSummary(SdkBaseModel):
    code_interpreter_identifier: str = Field(alias="codeInterpreterIdentifier")
    """The unique identifier of the code interpreter associated with the session. This identifier specifies which code
    interpreter environment is used for the session."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the code interpreter session. This identifier is used in operations that interact with
    the session."""

    name: Optional[str] = UNSET
    """The name of the code interpreter session. This name helps identify and manage the session."""

    status: StatusTerminatedOrStr
    """The current status of the code interpreter session. Possible values include ACTIVE, STOPPING, and STOPPED."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the code interpreter session was created. This value is in ISO 8601 format."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp when the code interpreter session was last updated. This value is in ISO 8601 format."""


class CodeInterpreterSessionSummaryDict(TypedDict):
    code_interpreter_identifier: str
    session_id: str
    name: NotRequired[str]
    status: StatusTerminatedOrStr
    created_at: RFC3339DateTime
    last_updated_at: NotRequired[RFC3339DateTime]
