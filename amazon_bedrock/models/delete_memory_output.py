from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_memory_output import StatusDeleteMemoryOutputOrStr


class DeleteMemoryOutput(SdkBaseModel):
    memory_id: str = Field(alias="memoryId")
    """The unique identifier of the deleted AgentCore Memory resource."""

    status: Optional[StatusDeleteMemoryOutputOrStr] = UNSET
    """The current status of the AgentCore Memory resource deletion."""


class DeleteMemoryOutputDict(TypedDict):
    memory_id: str
    status: NotRequired[StatusDeleteMemoryOutputOrStr]
