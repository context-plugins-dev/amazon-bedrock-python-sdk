from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageInputSource(SdkBaseModel):
    """Exactly one member is set."""

    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """The raw image bytes for the image. If you use an Amazon Web Services SDK, you don't need to encode the image
    bytes in base64."""


class ImageInputSourceDict(TypedDict):
    bytes_: NotRequired[str]
