from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_memories_api import StatusAmazonBedrockMemoriesApiOrStr


class MemorySummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the memory."""

    id: Optional[str] = UNSET
    """The unique identifier of the memory."""

    status: Optional[StatusAmazonBedrockMemoriesApiOrStr] = UNSET
    """The current status of the memory."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the memory was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the memory was last updated."""

    managed_by_resource_arn: Optional[str] = Field(default=UNSET, alias="managedByResourceArn")
    """ARN of the resource managing this memory (e.g. a harness). Null if not managed."""


class MemorySummaryDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[StatusAmazonBedrockMemoriesApiOrStr]
    created_at: str
    updated_at: str
    managed_by_resource_arn: NotRequired[str]
