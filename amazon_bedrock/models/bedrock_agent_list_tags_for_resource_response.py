from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The key-value pairs for the tags associated with the resource."""


class BedrockAgentListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
