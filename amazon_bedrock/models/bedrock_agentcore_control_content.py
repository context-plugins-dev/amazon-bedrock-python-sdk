from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlContent(SdkBaseModel):
    """Exactly one member is set."""

    raw_text: Optional[str] = Field(default=UNSET, alias="rawText")
    """The raw text content containing natural language descriptions of desired policy behavior. This text is processed
    by AI to generate corresponding Dogwood policy statements that match the described intent."""


class BedrockAgentcoreControlContentDict(TypedDict):
    raw_text: NotRequired[str]
