from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartAutomatedReasoningPolicyBuildWorkflowResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy."""

    build_workflow_id: str = Field(alias="buildWorkflowId")
    """The unique identifier of the newly started build workflow. Use this ID to track the workflow's progress and
    retrieve its results."""


class StartAutomatedReasoningPolicyBuildWorkflowResponseDict(TypedDict):
    policy_arn: str
    build_workflow_id: str
