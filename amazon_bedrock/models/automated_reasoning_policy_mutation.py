from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_add_rule_mutation import (
    AutomatedReasoningPolicyAddRuleMutation,
    AutomatedReasoningPolicyAddRuleMutationDict,
)
from .automated_reasoning_policy_add_type_mutation import (
    AutomatedReasoningPolicyAddTypeMutation,
    AutomatedReasoningPolicyAddTypeMutationDict,
)
from .automated_reasoning_policy_add_variable_mutation import (
    AutomatedReasoningPolicyAddVariableMutation,
    AutomatedReasoningPolicyAddVariableMutationDict,
)
from .automated_reasoning_policy_delete_rule_mutation import (
    AutomatedReasoningPolicyDeleteRuleMutation,
    AutomatedReasoningPolicyDeleteRuleMutationDict,
)
from .automated_reasoning_policy_delete_type_mutation import (
    AutomatedReasoningPolicyDeleteTypeMutation,
    AutomatedReasoningPolicyDeleteTypeMutationDict,
)
from .automated_reasoning_policy_delete_variable_mutation import (
    AutomatedReasoningPolicyDeleteVariableMutation,
    AutomatedReasoningPolicyDeleteVariableMutationDict,
)
from .automated_reasoning_policy_update_rule_mutation import (
    AutomatedReasoningPolicyUpdateRuleMutation,
    AutomatedReasoningPolicyUpdateRuleMutationDict,
)
from .automated_reasoning_policy_update_type_mutation import (
    AutomatedReasoningPolicyUpdateTypeMutation,
    AutomatedReasoningPolicyUpdateTypeMutationDict,
)
from .automated_reasoning_policy_update_variable_mutation import (
    AutomatedReasoningPolicyUpdateVariableMutation,
    AutomatedReasoningPolicyUpdateVariableMutationDict,
)


class AutomatedReasoningPolicyMutation(SdkBaseModel):
    """Exactly one member is set."""

    add_type: Optional[AutomatedReasoningPolicyAddTypeMutation] = Field(default=UNSET, alias="addType")
    update_type: Optional[AutomatedReasoningPolicyUpdateTypeMutation] = Field(default=UNSET, alias="updateType")
    delete_type: Optional[AutomatedReasoningPolicyDeleteTypeMutation] = Field(default=UNSET, alias="deleteType")
    add_variable: Optional[AutomatedReasoningPolicyAddVariableMutation] = Field(default=UNSET, alias="addVariable")
    update_variable: Optional[AutomatedReasoningPolicyUpdateVariableMutation] = Field(
        default=UNSET, alias="updateVariable"
    )
    delete_variable: Optional[AutomatedReasoningPolicyDeleteVariableMutation] = Field(
        default=UNSET, alias="deleteVariable"
    )
    add_rule: Optional[AutomatedReasoningPolicyAddRuleMutation] = Field(default=UNSET, alias="addRule")
    update_rule: Optional[AutomatedReasoningPolicyUpdateRuleMutation] = Field(default=UNSET, alias="updateRule")
    delete_rule: Optional[AutomatedReasoningPolicyDeleteRuleMutation] = Field(default=UNSET, alias="deleteRule")


class AutomatedReasoningPolicyMutationDict(TypedDict):
    add_type: NotRequired[AutomatedReasoningPolicyAddTypeMutationDict]
    update_type: NotRequired[AutomatedReasoningPolicyUpdateTypeMutationDict]
    delete_type: NotRequired[AutomatedReasoningPolicyDeleteTypeMutationDict]
    add_variable: NotRequired[AutomatedReasoningPolicyAddVariableMutationDict]
    update_variable: NotRequired[AutomatedReasoningPolicyUpdateVariableMutationDict]
    delete_variable: NotRequired[AutomatedReasoningPolicyDeleteVariableMutationDict]
    add_rule: NotRequired[AutomatedReasoningPolicyAddRuleMutationDict]
    update_rule: NotRequired[AutomatedReasoningPolicyUpdateRuleMutationDict]
    delete_rule: NotRequired[AutomatedReasoningPolicyDeleteRuleMutationDict]
