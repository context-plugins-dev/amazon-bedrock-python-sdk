from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_record_create_input import MemoryRecordCreateInput, MemoryRecordCreateInputDict
from .record_expiry_specification import RecordExpirySpecification, RecordExpirySpecificationDict


class MemoriesMemoryRecordsBatchCreateRequest(SdkBaseModel):
    records: list[MemoryRecordCreateInput]
    """A list of memory record creation inputs to be processed in the batch operation."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotent processing of the batch request."""

    record_expiry_specification: Optional[RecordExpirySpecification] = Field(
        default=UNSET, alias="recordExpirySpecification"
    )
    """Exactly one member is set."""


class MemoriesMemoryRecordsBatchCreateRequestDict(TypedDict):
    records: list[MemoryRecordCreateInputDict]
    client_token: NotRequired[str]
    record_expiry_specification: NotRequired[RecordExpirySpecificationDict]
