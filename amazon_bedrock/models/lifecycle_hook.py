from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lifecycle_hook_action import LifecycleHookAction, LifecycleHookActionDict


class LifecycleHook(SdkBaseModel):
    action: LifecycleHookAction
    """Exactly one member is set."""


class LifecycleHookDict(TypedDict):
    action: LifecycleHookActionDict
