from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format_input_image import FormatInputImageOrStr


class InputImage(SdkBaseModel):
    format: FormatInputImageOrStr
    """The format of the input image. Supported formats include png, gif, jpeg, and webp."""

    inline_content: str = Field(alias="inlineContent")
    """The base64-encoded image data for inline image content. Maximum size is 5MB."""


class InputImageDict(TypedDict):
    format: FormatInputImageOrStr
    inline_content: str
