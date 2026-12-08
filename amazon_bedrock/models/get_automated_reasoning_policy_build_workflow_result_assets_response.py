from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_build_result_assets import (
    AutomatedReasoningPolicyBuildResultAssets,
    AutomatedReasoningPolicyBuildResultAssetsDict,
)


class GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy."""

    build_workflow_id: str = Field(alias="buildWorkflowId")
    """The unique identifier of the build workflow."""

    build_workflow_assets: Optional[AutomatedReasoningPolicyBuildResultAssets] = Field(
        default=UNSET, alias="buildWorkflowAssets"
    )
    """Exactly one member is set."""


class GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponseDict(TypedDict):
    policy_arn: str
    build_workflow_id: str
    build_workflow_assets: NotRequired[AutomatedReasoningPolicyBuildResultAssetsDict]
