from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionsInvocationStepsRequestListInvocationSteps(SdkBaseModel):
    invocation_identifier: Optional[str] = Field(default=UNSET, alias="invocationIdentifier")
    """The unique identifier (in UUID format) for the invocation to list invocation steps for."""


class SessionsInvocationStepsRequestListInvocationStepsDict(TypedDict):
    invocation_identifier: NotRequired[str]
