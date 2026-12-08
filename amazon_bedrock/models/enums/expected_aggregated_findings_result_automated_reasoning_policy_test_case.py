from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedAggregatedFindingsResultAutomatedReasoningPolicyTestCase(str, Enum):
    """The expected result of the Automated Reasoning check for this test."""

    VALID = "VALID"
    INVALID = "INVALID"
    SATISFIABLE = "SATISFIABLE"
    IMPOSSIBLE = "IMPOSSIBLE"
    TRANSLATION_AMBIGUOUS = "TRANSLATION_AMBIGUOUS"
    TOO_COMPLEX = "TOO_COMPLEX"
    NO_TRANSLATION = "NO_TRANSLATION"

    __str__ = str.__str__


ExpectedAggregatedFindingsResultAutomatedReasoningPolicyTestCaseOrStr: TypeAlias = Annotated[
    ExpectedAggregatedFindingsResultAutomatedReasoningPolicyTestCase | str,
    open_enum_validator(ExpectedAggregatedFindingsResultAutomatedReasoningPolicyTestCase),
]
