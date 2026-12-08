from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_build_step_context import (
    AutomatedReasoningPolicyBuildStepContext,
    AutomatedReasoningPolicyBuildStepContextDict,
)
from .automated_reasoning_policy_build_step_message import (
    AutomatedReasoningPolicyBuildStepMessage,
    AutomatedReasoningPolicyBuildStepMessageDict,
)
from .automated_reasoning_policy_definition_element import (
    AutomatedReasoningPolicyDefinitionElement,
    AutomatedReasoningPolicyDefinitionElementDict,
)


class AutomatedReasoningPolicyBuildStep(SdkBaseModel):
    context: AutomatedReasoningPolicyBuildStepContext
    """Exactly one member is set."""

    prior_element: Optional[AutomatedReasoningPolicyDefinitionElement] = Field(default=UNSET, alias="priorElement")
    """Exactly one member is set."""

    messages: list[AutomatedReasoningPolicyBuildStepMessage]
    """A list of messages generated during this build step, including informational messages, warnings, and error
    details."""


class AutomatedReasoningPolicyBuildStepDict(TypedDict):
    context: AutomatedReasoningPolicyBuildStepContextDict
    prior_element: NotRequired[AutomatedReasoningPolicyDefinitionElementDict]
    messages: list[AutomatedReasoningPolicyBuildStepMessageDict]
