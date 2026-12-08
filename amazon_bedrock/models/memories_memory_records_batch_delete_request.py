from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .memory_record_delete_input import MemoryRecordDeleteInput, MemoryRecordDeleteInputDict


class MemoriesMemoryRecordsBatchDeleteRequest(SdkBaseModel):
    records: list[MemoryRecordDeleteInput]
    """A list of memory record deletion inputs to be processed in the batch operation."""


class MemoriesMemoryRecordsBatchDeleteRequestDict(TypedDict):
    records: list[MemoryRecordDeleteInputDict]
