from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conversational import Conversational, ConversationalDict
from .memory_json_data import MemoryJsonData, MemoryJsonDataDict


class PayloadType(SdkBaseModel):
    """Exactly one member is set."""

    conversational: Optional[Conversational] = UNSET
    blob: Optional[dict[str, Any]] = UNSET
    """The binary content of the payload."""

    json_value: Optional[MemoryJsonData] = Field(default=UNSET, alias="json")


class PayloadTypeDict(TypedDict):
    conversational: NotRequired[ConversationalDict]
    blob: NotRequired[dict[str, Any]]
    json_value: NotRequired[MemoryJsonDataDict]
