from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_harness_version_summary import StatusHarnessVersionSummaryOrStr


class HarnessVersionSummary(SdkBaseModel):
    harness_id: str = Field(alias="harnessId")
    """The ID of the harness."""

    harness_name: str = Field(alias="harnessName")
    """The name of the harness."""

    arn: str
    """The ARN of the harness."""

    harness_version: str = Field(alias="harnessVersion")
    """The version of the harness that this summary describes."""

    status: StatusHarnessVersionSummaryOrStr
    """The status of this harness version."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when this harness version was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when this harness version was last updated."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """Reason why the create or update operation for this harness version failed."""


class HarnessVersionSummaryDict(TypedDict):
    harness_id: str
    harness_name: str
    arn: str
    harness_version: str
    status: StatusHarnessVersionSummaryOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    failure_reason: NotRequired[str]
