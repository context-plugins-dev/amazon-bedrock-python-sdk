from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_harness_summary import StatusHarnessSummaryOrStr


class HarnessSummary(SdkBaseModel):
    harness_id: str = Field(alias="harnessId")
    """The ID of the harness."""

    harness_name: str = Field(alias="harnessName")
    """The name of the harness."""

    arn: str
    """The ARN of the harness."""

    status: StatusHarnessSummaryOrStr
    """The current status of the harness."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the harness was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the harness was last updated."""

    harness_version: Optional[str] = Field(default=UNSET, alias="harnessVersion")
    """The latest version of the harness."""


class HarnessSummaryDict(TypedDict):
    harness_id: str
    harness_name: str
    arn: str
    status: StatusHarnessSummaryOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    harness_version: NotRequired[str]
