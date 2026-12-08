from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KeyTypeArguments(SdkBaseModel):
    text: str
    """The text string to type. Maximum length: 10,000 characters."""


class KeyTypeArgumentsDict(TypedDict):
    text: str
