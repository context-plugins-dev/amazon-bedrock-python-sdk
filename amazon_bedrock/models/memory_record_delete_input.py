from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryRecordDeleteInput(SdkBaseModel):
    memory_record_id: str = Field(alias="memoryRecordId")
    """The unique ID of the memory record to be deleted."""

    namespace: Optional[str] = UNSET
    """The namespace of the memory record being deleted. This value is used for IAM condition key authorization."""


class MemoryRecordDeleteInputDict(TypedDict):
    memory_record_id: str
    namespace: NotRequired[str]
