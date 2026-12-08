from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_hook_event_bridge_target import HarnessHookEventBridgeTarget, HarnessHookEventBridgeTargetDict
from .harness_hook_lambda_target import HarnessHookLambdaTarget, HarnessHookLambdaTargetDict
from .harness_hook_sns_target import HarnessHookSnsTarget, HarnessHookSnsTargetDict


class HarnessHookTarget(SdkBaseModel):
    """Exactly one member is set."""

    lambda_: Optional[HarnessHookLambdaTarget] = Field(default=UNSET, alias="lambda")
    sns: Optional[HarnessHookSnsTarget] = UNSET
    event_bridge: Optional[HarnessHookEventBridgeTarget] = Field(default=UNSET, alias="eventBridge")


class HarnessHookTargetDict(TypedDict):
    lambda_: NotRequired[HarnessHookLambdaTargetDict]
    sns: NotRequired[HarnessHookSnsTargetDict]
    event_bridge: NotRequired[HarnessHookEventBridgeTargetDict]
