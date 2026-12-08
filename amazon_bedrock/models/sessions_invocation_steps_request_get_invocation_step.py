from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SessionsInvocationStepsRequestGetInvocationStep(SdkBaseModel):
    invocation_identifier: str = Field(alias="invocationIdentifier")
    """The unique identifier for the invocation in UUID format."""


class SessionsInvocationStepsRequestGetInvocationStepDict(TypedDict):
    invocation_identifier: str
