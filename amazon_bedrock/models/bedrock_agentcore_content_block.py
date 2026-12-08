from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_bedrock_agentcore_content_block import TypeBedrockAgentcoreContentBlockOrStr
from .resource_content import ResourceContent, ResourceContentDict


class BedrockAgentcoreContentBlock(SdkBaseModel):
    type_: TypeBedrockAgentcoreContentBlockOrStr = Field(alias="type")
    """The type of content in the block."""

    text: Optional[str] = UNSET
    """The text content of the block."""

    data: Optional[str] = UNSET
    """The binary data content of the block."""

    mime_type: Optional[str] = Field(default=UNSET, alias="mimeType")
    """The MIME type of the content."""

    uri: Optional[str] = UNSET
    """The URI of the content."""

    name: Optional[str] = UNSET
    """The name of the content block."""

    description: Optional[str] = UNSET
    """The description of the content block."""

    size: Optional[int] = UNSET
    """The size of the content in bytes."""

    resource: Optional[ResourceContent] = UNSET


class BedrockAgentcoreContentBlockDict(TypedDict):
    type_: TypeBedrockAgentcoreContentBlockOrStr
    text: NotRequired[str]
    data: NotRequired[str]
    mime_type: NotRequired[str]
    uri: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    size: NotRequired[int]
    resource: NotRequired[ResourceContentDict]
