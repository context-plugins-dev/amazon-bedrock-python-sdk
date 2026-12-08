from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeInterpreterInvocationInput(SdkBaseModel):
    code: Optional[str] = UNSET
    """The code for the code interpreter to use."""

    files: Optional[list[str]] = UNSET
    """Files that are uploaded for code interpreter to use."""


class CodeInterpreterInvocationInputDict(TypedDict):
    code: NotRequired[str]
    files: NotRequired[list[str]]
