from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conversational_amazon_bedrock_operations_api import (
    ConversationalAmazonBedrockOperationsApi,
    ConversationalAmazonBedrockOperationsApiDict,
)
from .memory_json_data import MemoryJsonData, MemoryJsonDataDict


class IngestPayloadType(SdkBaseModel):
    """Exactly one member is set."""

    conversational: Optional[ConversationalAmazonBedrockOperationsApi] = UNSET
    json_value: Optional[MemoryJsonData] = Field(default=UNSET, alias="json")


class IngestPayloadTypeDict(TypedDict):
    conversational: NotRequired[ConversationalAmazonBedrockOperationsApiDict]
    json_value: NotRequired[MemoryJsonDataDict]
