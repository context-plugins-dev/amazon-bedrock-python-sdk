from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PromptVariableValues(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text value that the variable maps to."""


class PromptVariableValuesDict(TypedDict):
    text: NotRequired[str]
