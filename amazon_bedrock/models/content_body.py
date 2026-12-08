from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_input import ImageInput, ImageInputDict


class ContentBody(SdkBaseModel):
    body: Optional[str] = UNSET
    """The body of the API response."""

    images: Optional[list[ImageInput]] = UNSET
    """Lists details, including format and source, for the image in the response from the function call. You can specify
    only one image and the function in the returnControlInvocationResults must be a computer use action. For more
    information, see Configure an Amazon Bedrock Agent to complete tasks with computer use tools."""


class ContentBodyDict(TypedDict):
    body: NotRequired[str]
    images: NotRequired[list[ImageInputDict]]
