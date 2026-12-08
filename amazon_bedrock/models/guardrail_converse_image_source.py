from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailConverseImageSource(SdkBaseModel):
    """Exactly one member is set."""

    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """The raw image bytes for the image."""


class GuardrailConverseImageSourceDict(TypedDict):
    bytes_: NotRequired[str]
