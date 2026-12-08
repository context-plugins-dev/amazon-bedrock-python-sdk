from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness_hook_target import HarnessHookTarget, HarnessHookTargetDict


class HarnessAfterInvocationHook(SdkBaseModel):
    name: str
    """The name of the hook."""

    target: HarnessHookTarget
    """Exactly one member is set."""


class HarnessAfterInvocationHookDict(TypedDict):
    name: str
    target: HarnessHookTargetDict
