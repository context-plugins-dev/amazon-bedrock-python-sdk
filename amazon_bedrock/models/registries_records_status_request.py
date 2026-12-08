from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_registries_records_status_request import StatusRegistriesRecordsStatusRequestOrStr


class RegistriesRecordsStatusRequest(SdkBaseModel):
    status: StatusRegistriesRecordsStatusRequestOrStr
    """The target status for the registry record."""

    status_reason: str = Field(alias="statusReason")
    """The reason for the status change, such as why the record was approved or rejected."""


class RegistriesRecordsStatusRequestDict(TypedDict):
    status: StatusRegistriesRecordsStatusRequestOrStr
    status_reason: str
