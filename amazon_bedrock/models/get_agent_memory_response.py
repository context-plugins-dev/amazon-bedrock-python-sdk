from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory import Memory, MemoryDict


class GetAgentMemoryResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxItems value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""

    memory_contents: Optional[list[Memory]] = Field(default=UNSET, alias="memoryContents")
    """Contains details of the sessions stored in the memory"""


class GetAgentMemoryResponseDict(TypedDict):
    next_token: NotRequired[str]
    memory_contents: NotRequired[list[MemoryDict]]
