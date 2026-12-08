from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_create_registry_record_response import StatusCreateRegistryRecordResponseOrStr


class CreateRegistryRecordResponse(SdkBaseModel):
    record_arn: str = Field(alias="recordArn")
    """The Amazon Resource Name (ARN) of the created registry record."""

    status: StatusCreateRegistryRecordResponseOrStr
    """The status of the registry record. Set to CREATING while the asynchronous workflow is in progress."""


class CreateRegistryRecordResponseDict(TypedDict):
    record_arn: str
    status: StatusCreateRegistryRecordResponseOrStr
