from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .memory_record import MemoryRecord, MemoryRecordDict


class GetMemoryRecordOutput(SdkBaseModel):
    memory_record: MemoryRecord = Field(alias="memoryRecord")


class GetMemoryRecordOutputDict(TypedDict):
    memory_record: MemoryRecordDict
