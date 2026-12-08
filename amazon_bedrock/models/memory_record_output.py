from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_memoryrecords_api import StatusAmazonBedrockMemoryrecordsApiOrStr


class MemoryRecordOutput(SdkBaseModel):
    memory_record_id: str = Field(alias="memoryRecordId")
    """The unique ID associated to the memory record."""

    status: StatusAmazonBedrockMemoryrecordsApiOrStr
    """The status of the memory record operation (e.g., SUCCEEDED, FAILED)."""

    request_identifier: Optional[str] = Field(default=UNSET, alias="requestIdentifier")
    """The client-provided identifier that was used to track this record operation."""

    error_code: Optional[int] = Field(default=UNSET, alias="errorCode")
    """The error code returned when the memory record operation fails."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A human-readable error message describing why the memory record operation failed."""


class MemoryRecordOutputDict(TypedDict):
    memory_record_id: str
    status: StatusAmazonBedrockMemoryrecordsApiOrStr
    request_identifier: NotRequired[str]
    error_code: NotRequired[int]
    error_message: NotRequired[str]
