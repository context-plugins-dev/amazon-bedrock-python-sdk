from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_failed import StatusFailedOrStr


class FlowVersionSummary(SdkBaseModel):
    id: str
    """The unique identifier of the flow."""

    arn: str
    """The Amazon Resource Name (ARN) of the flow that the version belongs to."""

    status: StatusFailedOrStr
    """The status of the flow."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at the version was created."""

    version: str
    """The version of the flow."""


class FlowVersionSummaryDict(TypedDict):
    id: str
    arn: str
    status: StatusFailedOrStr
    created_at: RFC3339DateTime
    version: str
