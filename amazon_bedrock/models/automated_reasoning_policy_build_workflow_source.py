from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_definition import (
    AutomatedReasoningPolicyDefinition,
    AutomatedReasoningPolicyDefinitionDict,
)
from .automated_reasoning_policy_workflow_type_content import (
    AutomatedReasoningPolicyWorkflowTypeContent,
    AutomatedReasoningPolicyWorkflowTypeContentDict,
)


class AutomatedReasoningPolicyBuildWorkflowSource(SdkBaseModel):
    policy_definition: Optional[AutomatedReasoningPolicyDefinition] = Field(default=UNSET, alias="policyDefinition")
    workflow_content: Optional[AutomatedReasoningPolicyWorkflowTypeContent] = Field(
        default=UNSET, alias="workflowContent"
    )
    """Exactly one member is set."""


class AutomatedReasoningPolicyBuildWorkflowSourceDict(TypedDict):
    policy_definition: NotRequired[AutomatedReasoningPolicyDefinitionDict]
    workflow_content: NotRequired[AutomatedReasoningPolicyWorkflowTypeContentDict]
