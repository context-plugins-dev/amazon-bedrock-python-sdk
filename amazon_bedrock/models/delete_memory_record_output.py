from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteMemoryRecordOutput(SdkBaseModel):
    memory_record_id: str = Field(alias="memoryRecordId")
    """The identifier of the memory record that was deleted."""


class DeleteMemoryRecordOutputDict(TypedDict):
    memory_record_id: str
