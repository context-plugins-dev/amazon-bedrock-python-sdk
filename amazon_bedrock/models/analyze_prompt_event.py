from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyzePromptEvent(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message describing the analysis of the prompt."""


class AnalyzePromptEventDict(TypedDict):
    message: NotRequired[str]
