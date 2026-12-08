from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequest(str, Enum):
    """The expected result of the Automated Reasoning check. Valid values include: , TOO_COMPLEX, and NO_TRANSLATIONS.
    VALID - The claims are true. The claims are implied by the premises and the Automated Reasoning policy. Given the
    Automated Reasoning policy and premises, it is not possible for these claims to be false. In other words, there are
    no alternative answers that are true that contradict the claims. INVALID - The claims are false. The claims are not
    implied by the premises and Automated Reasoning policy. Furthermore, there exists different claims that are
    consistent with the premises and A"""

    VALID = "VALID"
    INVALID = "INVALID"
    SATISFIABLE = "SATISFIABLE"
    IMPOSSIBLE = "IMPOSSIBLE"
    TRANSLATION_AMBIGUOUS = "TRANSLATION_AMBIGUOUS"
    TOO_COMPLEX = "TOO_COMPLEX"
    NO_TRANSLATION = "NO_TRANSLATION"

    __str__ = str.__str__


ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestOrStr: TypeAlias = Annotated[
    ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequest | str,
    open_enum_validator(ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequest),
]
