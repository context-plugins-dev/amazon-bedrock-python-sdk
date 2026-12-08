from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .memory_record_output import MemoryRecordOutput, MemoryRecordOutputDict


class BatchCreateMemoryRecordsOutput(SdkBaseModel):
    successful_records: list[MemoryRecordOutput] = Field(alias="successfulRecords")
    """A list of memory records that were successfully created during the batch operation."""

    failed_records: list[MemoryRecordOutput] = Field(alias="failedRecords")
    """A list of memory records that failed to be created, including error details for each failure."""


class BatchCreateMemoryRecordsOutputDict(TypedDict):
    successful_records: list[MemoryRecordOutputDict]
    failed_records: list[MemoryRecordOutputDict]
