from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_record_update_input import MemoryRecordUpdateInput, MemoryRecordUpdateInputDict
from .record_expiry_specification import RecordExpirySpecification, RecordExpirySpecificationDict


class MemoriesMemoryRecordsBatchUpdateRequest(SdkBaseModel):
    records: list[MemoryRecordUpdateInput]
    """A list of memory record update inputs to be processed in the batch operation."""

    record_expiry_specification: Optional[RecordExpirySpecification] = Field(
        default=UNSET, alias="recordExpirySpecification"
    )
    """Exactly one member is set."""


class MemoriesMemoryRecordsBatchUpdateRequestDict(TypedDict):
    records: list[MemoryRecordUpdateInputDict]
    record_expiry_specification: NotRequired[RecordExpirySpecificationDict]
