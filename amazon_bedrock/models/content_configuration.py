from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.level_amazon_bedrock_memories_api import LevelAmazonBedrockMemoriesApiOrStr


class ContentConfiguration(SdkBaseModel):
    type_: Literal["MEMORY_RECORDS"] = Field(default="MEMORY_RECORDS", alias="type")
    """Type of content to stream."""

    level: Optional[LevelAmazonBedrockMemoriesApiOrStr] = UNSET
    """Level of detail for streamed content."""


class ContentConfigurationDict(TypedDict):
    type_: Literal["MEMORY_RECORDS"]
    level: NotRequired[LevelAmazonBedrockMemoriesApiOrStr]
