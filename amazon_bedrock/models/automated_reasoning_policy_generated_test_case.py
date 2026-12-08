from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.expected_aggregated_findings_result import ExpectedAggregatedFindingsResultOrStr


class AutomatedReasoningPolicyGeneratedTestCase(SdkBaseModel):
    query_content: str = Field(alias="queryContent")
    """The input query or prompt that generated the content. This provides context for the validation."""

    guard_content: str = Field(alias="guardContent")
    """The output content that's validated by the Automated Reasoning policy. This represents the foundation model
    response that will be checked for accuracy."""

    expected_aggregated_findings_result: ExpectedAggregatedFindingsResultOrStr = Field(
        alias="expectedAggregatedFindingsResult"
    )
    """The expected results of the generated test case. Possible values include: VALID - The claims are true. The claims
    are implied by the premises and the Automated Reasoning policy. Given the Automated Reasoning policy and premises,
    it is not possible for these claims to be false. In other words, there are no alternative answers that are true that
    contradict the claims. INVALID - The claims are false. The claims are not implied by the premises and Automated
    Reasoning policy. Furthermore, there exists different claims that are consistent with the premises and Automated
    Reasoning policy. SATISFIABLE"""


class AutomatedReasoningPolicyGeneratedTestCaseDict(TypedDict):
    query_content: str
    guard_content: str
    expected_aggregated_findings_result: ExpectedAggregatedFindingsResultOrStr
