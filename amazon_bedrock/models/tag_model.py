from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str
    """Key for the tag."""

    value: str
    """Value for the tag."""


class TagModelDict(TypedDict):
    key: str
    value: str
