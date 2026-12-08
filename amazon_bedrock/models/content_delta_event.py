from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContentDeltaEvent(SdkBaseModel):
    stdout: Optional[str] = UNSET
    """The standard output content from the command execution. This field contains the incremental output written to
    stdout by the executing command."""

    stderr: Optional[str] = UNSET
    """The standard error content from the command execution. This field contains the incremental output written to
    stderr by the executing command."""


class ContentDeltaEventDict(TypedDict):
    stdout: NotRequired[str]
    stderr: NotRequired[str]
