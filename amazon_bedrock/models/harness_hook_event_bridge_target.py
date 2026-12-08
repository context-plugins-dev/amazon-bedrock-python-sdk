from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HarnessHookEventBridgeTarget(SdkBaseModel):
    arn: str
    """The ARN of the Amazon EventBridge event bus to send hook events to."""


class HarnessHookEventBridgeTargetDict(TypedDict):
    arn: str
