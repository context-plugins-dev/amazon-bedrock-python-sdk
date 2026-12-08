from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartAutomatedReasoningPolicyTestWorkflowResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the policy for which the test workflow was started."""


class StartAutomatedReasoningPolicyTestWorkflowResponseDict(TypedDict):
    policy_arn: str
