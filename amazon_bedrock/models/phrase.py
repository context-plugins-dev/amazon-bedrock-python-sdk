from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Phrase(SdkBaseModel):
    text: str
    display_as_text: Optional[str] = Field(default=UNSET, alias="displayAsText")


class PhraseDict(TypedDict):
    text: str
    display_as_text: NotRequired[str]
