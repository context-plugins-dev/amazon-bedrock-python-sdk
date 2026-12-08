from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDisjointRuleSet(SdkBaseModel):
    variables: list[str]
    """The set of variables that are used by the rules in this disjoint set."""

    rules: list[str]
    """The list of rules that form this disjoint set, all operating on the same set of variables."""


class AutomatedReasoningPolicyDisjointRuleSetDict(TypedDict):
    variables: list[str]
    rules: list[str]
