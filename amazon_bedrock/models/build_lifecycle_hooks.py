from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_hook import LifecycleHook, LifecycleHookDict


class BuildLifecycleHooks(SdkBaseModel):
    warmup: Optional[LifecycleHook] = UNSET


class BuildLifecycleHooksDict(TypedDict):
    warmup: NotRequired[LifecycleHookDict]
