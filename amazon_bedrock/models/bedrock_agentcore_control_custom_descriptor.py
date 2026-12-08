from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlCustomDescriptor(SdkBaseModel):
    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The custom descriptor content as a valid JSON document. You can define any custom schema that describes your
    resource."""


class BedrockAgentcoreControlCustomDescriptorDict(TypedDict):
    inline_content: NotRequired[str]
