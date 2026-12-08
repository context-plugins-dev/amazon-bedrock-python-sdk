from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomDescriptor(SdkBaseModel):
    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The inline content of the custom descriptor."""


class CustomDescriptorDict(TypedDict):
    inline_content: NotRequired[str]
