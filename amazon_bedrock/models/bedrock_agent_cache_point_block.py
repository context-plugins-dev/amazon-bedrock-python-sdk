from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentCachePointBlock(SdkBaseModel):
    type_: Literal["default"] = Field(default="default", alias="type")
    """Indicates that the CachePointBlock is of the default type"""


class BedrockAgentCachePointBlockDict(TypedDict):
    type_: Literal["default"]
