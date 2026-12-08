from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Resource(SdkBaseModel):
    """Exactly one member is set."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the resource. This globally unique identifier specifies the exact resource that
    policies will be evaluated against for access control decisions."""


class ResourceDict(TypedDict):
    arn: NotRequired[str]
