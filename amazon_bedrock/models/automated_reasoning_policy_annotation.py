from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_add_rule_annotation import (
    AutomatedReasoningPolicyAddRuleAnnotation,
    AutomatedReasoningPolicyAddRuleAnnotationDict,
)
from .automated_reasoning_policy_add_rule_from_natural_language_annotation import (
    AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotation,
    AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotationDict,
)
from .automated_reasoning_policy_add_type_annotation import (
    AutomatedReasoningPolicyAddTypeAnnotation,
    AutomatedReasoningPolicyAddTypeAnnotationDict,
)
from .automated_reasoning_policy_add_variable_annotation import (
    AutomatedReasoningPolicyAddVariableAnnotation,
    AutomatedReasoningPolicyAddVariableAnnotationDict,
)
from .automated_reasoning_policy_delete_rule_annotation import (
    AutomatedReasoningPolicyDeleteRuleAnnotation,
    AutomatedReasoningPolicyDeleteRuleAnnotationDict,
)
from .automated_reasoning_policy_delete_type_annotation import (
    AutomatedReasoningPolicyDeleteTypeAnnotation,
    AutomatedReasoningPolicyDeleteTypeAnnotationDict,
)
from .automated_reasoning_policy_delete_variable_annotation import (
    AutomatedReasoningPolicyDeleteVariableAnnotation,
    AutomatedReasoningPolicyDeleteVariableAnnotationDict,
)
from .automated_reasoning_policy_ingest_content_annotation import (
    AutomatedReasoningPolicyIngestContentAnnotation,
    AutomatedReasoningPolicyIngestContentAnnotationDict,
)
from .automated_reasoning_policy_update_from_rule_feedback_annotation import (
    AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotation,
    AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotationDict,
)
from .automated_reasoning_policy_update_from_scenario_feedback_annotation import (
    AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotation,
    AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotationDict,
)
from .automated_reasoning_policy_update_rule_annotation import (
    AutomatedReasoningPolicyUpdateRuleAnnotation,
    AutomatedReasoningPolicyUpdateRuleAnnotationDict,
)
from .automated_reasoning_policy_update_type_annotation import (
    AutomatedReasoningPolicyUpdateTypeAnnotation,
    AutomatedReasoningPolicyUpdateTypeAnnotationDict,
)
from .automated_reasoning_policy_update_variable_annotation import (
    AutomatedReasoningPolicyUpdateVariableAnnotation,
    AutomatedReasoningPolicyUpdateVariableAnnotationDict,
)


class AutomatedReasoningPolicyAnnotation(SdkBaseModel):
    """Exactly one member is set."""

    add_type: Optional[AutomatedReasoningPolicyAddTypeAnnotation] = Field(default=UNSET, alias="addType")
    update_type: Optional[AutomatedReasoningPolicyUpdateTypeAnnotation] = Field(default=UNSET, alias="updateType")
    delete_type: Optional[AutomatedReasoningPolicyDeleteTypeAnnotation] = Field(default=UNSET, alias="deleteType")
    add_variable: Optional[AutomatedReasoningPolicyAddVariableAnnotation] = Field(default=UNSET, alias="addVariable")
    update_variable: Optional[AutomatedReasoningPolicyUpdateVariableAnnotation] = Field(
        default=UNSET, alias="updateVariable"
    )
    delete_variable: Optional[AutomatedReasoningPolicyDeleteVariableAnnotation] = Field(
        default=UNSET, alias="deleteVariable"
    )
    add_rule: Optional[AutomatedReasoningPolicyAddRuleAnnotation] = Field(default=UNSET, alias="addRule")
    update_rule: Optional[AutomatedReasoningPolicyUpdateRuleAnnotation] = Field(default=UNSET, alias="updateRule")
    delete_rule: Optional[AutomatedReasoningPolicyDeleteRuleAnnotation] = Field(default=UNSET, alias="deleteRule")
    add_rule_from_natural_language: Optional[AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotation] = Field(
        default=UNSET, alias="addRuleFromNaturalLanguage"
    )
    update_from_rules_feedback: Optional[AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotation] = Field(
        default=UNSET, alias="updateFromRulesFeedback"
    )
    update_from_scenario_feedback: Optional[AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotation] = Field(
        default=UNSET, alias="updateFromScenarioFeedback"
    )
    ingest_content: Optional[AutomatedReasoningPolicyIngestContentAnnotation] = Field(
        default=UNSET, alias="ingestContent"
    )


class AutomatedReasoningPolicyAnnotationDict(TypedDict):
    add_type: NotRequired[AutomatedReasoningPolicyAddTypeAnnotationDict]
    update_type: NotRequired[AutomatedReasoningPolicyUpdateTypeAnnotationDict]
    delete_type: NotRequired[AutomatedReasoningPolicyDeleteTypeAnnotationDict]
    add_variable: NotRequired[AutomatedReasoningPolicyAddVariableAnnotationDict]
    update_variable: NotRequired[AutomatedReasoningPolicyUpdateVariableAnnotationDict]
    delete_variable: NotRequired[AutomatedReasoningPolicyDeleteVariableAnnotationDict]
    add_rule: NotRequired[AutomatedReasoningPolicyAddRuleAnnotationDict]
    update_rule: NotRequired[AutomatedReasoningPolicyUpdateRuleAnnotationDict]
    delete_rule: NotRequired[AutomatedReasoningPolicyDeleteRuleAnnotationDict]
    add_rule_from_natural_language: NotRequired[AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotationDict]
    update_from_rules_feedback: NotRequired[AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotationDict]
    update_from_scenario_feedback: NotRequired[AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotationDict]
    ingest_content: NotRequired[AutomatedReasoningPolicyIngestContentAnnotationDict]
