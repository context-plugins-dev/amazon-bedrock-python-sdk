from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePromptResponse(SdkBaseModel):
    id: str
    """The unique identifier of the prompt that was deleted."""

    version: Optional[str] = UNSET
    """The version of the prompt that was deleted."""


class DeletePromptResponseDict(TypedDict):
    id: str
    version: NotRequired[str]
