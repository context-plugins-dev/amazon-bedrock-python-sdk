from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_update_registry_record_status_response import StatusUpdateRegistryRecordStatusResponseOrStr


class UpdateRegistryRecordStatusResponse(SdkBaseModel):
    registry_arn: str = Field(alias="registryArn")
    """The Amazon Resource Name (ARN) of the registry that contains the record."""

    record_arn: str = Field(alias="recordArn")
    """The Amazon Resource Name (ARN) of the registry record."""

    record_id: str = Field(alias="recordId")
    """The unique identifier of the registry record."""

    status: StatusUpdateRegistryRecordStatusResponseOrStr
    """The resulting status of the registry record."""

    status_reason: str = Field(alias="statusReason")
    """The reason for the status change."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the record was last updated."""


class UpdateRegistryRecordStatusResponseDict(TypedDict):
    registry_arn: str
    record_arn: str
    record_id: str
    status: StatusUpdateRegistryRecordStatusResponseOrStr
    status_reason: str
    updated_at: RFC3339DateTime
