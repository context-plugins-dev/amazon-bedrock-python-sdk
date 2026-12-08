from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VersionCreatedBySource(SdkBaseModel):
    name: str
    """The name of the source (for example, user, optimization-job, or system)."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the source, if applicable (for example, a user ARN or optimization job ARN)."""


class VersionCreatedBySourceDict(TypedDict):
    name: str
    arn: NotRequired[str]
