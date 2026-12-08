from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_post_lifecycle_hook_action import HttpPostLifecycleHookAction, HttpPostLifecycleHookActionDict


class LifecycleHookAction(SdkBaseModel):
    """Exactly one member is set."""

    http_post: Optional[HttpPostLifecycleHookAction] = Field(default=UNSET, alias="httpPost")


class LifecycleHookActionDict(TypedDict):
    http_post: NotRequired[HttpPostLifecycleHookActionDict]
