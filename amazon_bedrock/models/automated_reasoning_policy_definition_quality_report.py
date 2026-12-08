from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_definition_type_value_pair import (
    AutomatedReasoningPolicyDefinitionTypeValuePair,
    AutomatedReasoningPolicyDefinitionTypeValuePairDict,
)
from .automated_reasoning_policy_disjoint_rule_set import (
    AutomatedReasoningPolicyDisjointRuleSet,
    AutomatedReasoningPolicyDisjointRuleSetDict,
)


class AutomatedReasoningPolicyDefinitionQualityReport(SdkBaseModel):
    type_count: int = Field(alias="typeCount")
    """The total number of custom types defined in the policy."""

    variable_count: int = Field(alias="variableCount")
    """The total number of variables defined in the policy."""

    rule_count: int = Field(alias="ruleCount")
    """The total number of rules defined in the policy."""

    unused_types: list[str] = Field(alias="unusedTypes")
    """A list of custom types that are defined but not referenced by any variables or rules, suggesting they may be
    unnecessary."""

    unused_type_values: list[AutomatedReasoningPolicyDefinitionTypeValuePair] = Field(alias="unusedTypeValues")
    """A list of type values that are defined but never used in any rules, indicating potential cleanup
    opportunities."""

    unused_variables: list[str] = Field(alias="unusedVariables")
    """A list of variables that are defined but not referenced by any rules, suggesting they may be unnecessary."""

    conflicting_rules: list[str] = Field(alias="conflictingRules")
    """A list of rules that may conflict with each other, potentially leading to inconsistent policy behavior."""

    disjoint_rule_sets: list[AutomatedReasoningPolicyDisjointRuleSet] = Field(alias="disjointRuleSets")
    """Groups of rules that operate on completely separate sets of variables, indicating the policy may be addressing
    multiple unrelated concerns."""


class AutomatedReasoningPolicyDefinitionQualityReportDict(TypedDict):
    type_count: int
    variable_count: int
    rule_count: int
    unused_types: list[str]
    unused_type_values: list[AutomatedReasoningPolicyDefinitionTypeValuePairDict]
    unused_variables: list[str]
    conflicting_rules: list[str]
    disjoint_rule_sets: list[AutomatedReasoningPolicyDisjointRuleSetDict]
