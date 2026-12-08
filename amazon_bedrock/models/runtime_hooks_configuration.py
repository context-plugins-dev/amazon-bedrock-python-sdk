from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .build_lifecycle_hooks import BuildLifecycleHooks, BuildLifecycleHooksDict


class RuntimeHooksConfiguration(SdkBaseModel):
    build: Optional[BuildLifecycleHooks] = UNSET


class RuntimeHooksConfigurationDict(TypedDict):
    build: NotRequired[BuildLifecycleHooksDict]
