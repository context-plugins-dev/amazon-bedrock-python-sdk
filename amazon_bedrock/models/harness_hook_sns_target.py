from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HarnessHookSnsTarget(SdkBaseModel):
    arn: str
    """The ARN of the Amazon SNS topic to publish hook events to."""


class HarnessHookSnsTargetDict(TypedDict):
    arn: str
