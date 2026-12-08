from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPolicyAnnotatedLine(SdkBaseModel):
    line_number: Optional[int] = Field(default=UNSET, alias="lineNumber")
    """The line number of this text within the source document."""

    line_text: Optional[str] = Field(default=UNSET, alias="lineText")
    """The actual text content of this line from the source document."""


class AutomatedReasoningPolicyAnnotatedLineDict(TypedDict):
    line_number: NotRequired[int]
    line_text: NotRequired[str]
