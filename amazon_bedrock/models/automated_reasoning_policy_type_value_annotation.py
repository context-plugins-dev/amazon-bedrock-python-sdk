from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_add_type_value import (
    AutomatedReasoningPolicyAddTypeValue,
    AutomatedReasoningPolicyAddTypeValueDict,
)
from .automated_reasoning_policy_delete_type_value import (
    AutomatedReasoningPolicyDeleteTypeValue,
    AutomatedReasoningPolicyDeleteTypeValueDict,
)
from .automated_reasoning_policy_update_type_value import (
    AutomatedReasoningPolicyUpdateTypeValue,
    AutomatedReasoningPolicyUpdateTypeValueDict,
)


class AutomatedReasoningPolicyTypeValueAnnotation(SdkBaseModel):
    """Exactly one member is set."""

    add_type_value: Optional[AutomatedReasoningPolicyAddTypeValue] = Field(default=UNSET, alias="addTypeValue")
    update_type_value: Optional[AutomatedReasoningPolicyUpdateTypeValue] = Field(default=UNSET, alias="updateTypeValue")
    delete_type_value: Optional[AutomatedReasoningPolicyDeleteTypeValue] = Field(default=UNSET, alias="deleteTypeValue")


class AutomatedReasoningPolicyTypeValueAnnotationDict(TypedDict):
    add_type_value: NotRequired[AutomatedReasoningPolicyAddTypeValueDict]
    update_type_value: NotRequired[AutomatedReasoningPolicyUpdateTypeValueDict]
    delete_type_value: NotRequired[AutomatedReasoningPolicyDeleteTypeValueDict]
