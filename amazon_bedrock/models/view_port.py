from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ViewPort(SdkBaseModel):
    width: int
    """The width of the viewport in pixels. This value determines the horizontal dimension of the visible area. Valid
    values range from 800 to 1920 pixels."""

    height: int
    """The height of the viewport in pixels. This value determines the vertical dimension of the visible area. Valid
    values range from 600 to 1080 pixels."""


class ViewPortDict(TypedDict):
    width: int
    height: int
