from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionsInvocationsRequest(SdkBaseModel):
    invocation_id: Optional[str] = Field(default=UNSET, alias="invocationId")
    """A unique identifier for the invocation in UUID format."""

    description: Optional[str] = UNSET
    """A description for the interactions in the invocation. For example, "User asking about weather in Seattle"."""


class SessionsInvocationsRequestDict(TypedDict):
    invocation_id: NotRequired[str]
    description: NotRequired[str]
