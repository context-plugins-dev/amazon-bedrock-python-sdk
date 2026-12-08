from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_submit_registry_record_for_approval_response import (
    StatusSubmitRegistryRecordForApprovalResponseOrStr,
)


class SubmitRegistryRecordForApprovalResponse(SdkBaseModel):
    registry_arn: str = Field(alias="registryArn")
    """The Amazon Resource Name (ARN) of the registry that contains the record."""

    record_arn: str = Field(alias="recordArn")
    """The Amazon Resource Name (ARN) of the registry record."""

    record_id: str = Field(alias="recordId")
    """The unique identifier of the registry record."""

    status: StatusSubmitRegistryRecordForApprovalResponseOrStr
    """The resulting status of the registry record after submission."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the record was last updated."""


class SubmitRegistryRecordForApprovalResponseDict(TypedDict):
    registry_arn: str
    record_arn: str
    record_id: str
    status: StatusSubmitRegistryRecordForApprovalResponseOrStr
    updated_at: RFC3339DateTime
