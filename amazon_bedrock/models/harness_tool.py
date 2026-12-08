from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_bedrock_harnesses_api import TypeAmazonBedrockHarnessesApiOrStr
from .harness_tool_configuration import HarnessToolConfiguration, HarnessToolConfigurationDict


class HarnessTool(SdkBaseModel):
    type_: TypeAmazonBedrockHarnessesApiOrStr = Field(alias="type")
    """The type of tool."""

    name: Optional[str] = UNSET
    """Unique name for the tool. If not provided, a name will be inferred or generated."""

    config: Optional[HarnessToolConfiguration] = UNSET
    """Exactly one member is set."""


class HarnessToolDict(TypedDict):
    type_: TypeAmazonBedrockHarnessesApiOrStr
    name: NotRequired[str]
    config: NotRequired[HarnessToolConfigurationDict]
