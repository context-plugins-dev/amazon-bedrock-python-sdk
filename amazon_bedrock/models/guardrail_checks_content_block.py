from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailChecksContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text content to evaluate."""


class GuardrailChecksContentBlockDict(TypedDict):
    text: NotRequired[str]
