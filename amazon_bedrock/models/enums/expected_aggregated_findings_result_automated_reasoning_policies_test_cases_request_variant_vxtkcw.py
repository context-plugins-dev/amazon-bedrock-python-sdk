from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestVariantVxtkcw(str, Enum):
    """The updated expected result of the Automated Reasoning check."""

    VALID = "VALID"
    INVALID = "INVALID"
    SATISFIABLE = "SATISFIABLE"
    IMPOSSIBLE = "IMPOSSIBLE"
    TRANSLATION_AMBIGUOUS = "TRANSLATION_AMBIGUOUS"
    TOO_COMPLEX = "TOO_COMPLEX"
    NO_TRANSLATION = "NO_TRANSLATION"

    __str__ = str.__str__


ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestVariantVxtkcwOrStr: TypeAlias = Annotated[
    ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestVariantVxtkcw | str,
    open_enum_validator(ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestVariantVxtkcw),
]
