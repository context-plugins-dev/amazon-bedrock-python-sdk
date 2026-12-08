from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateInvocationResponse(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier for the session associated with the invocation."""

    invocation_id: str = Field(alias="invocationId")
    """The unique identifier for the invocation."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp for when the invocation was created."""


class CreateInvocationResponseDict(TypedDict):
    session_id: str
    invocation_id: str
    created_at: RFC3339DateTime
