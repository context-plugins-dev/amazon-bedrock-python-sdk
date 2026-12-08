from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_statement_location import (
    AutomatedReasoningPolicyStatementLocation,
    AutomatedReasoningPolicyStatementLocationDict,
)


class AutomatedReasoningPolicyAtomicStatement(SdkBaseModel):
    id: str
    """A unique identifier for this atomic statement within the fidelity report."""

    text: str
    """The actual text content of the atomic statement as extracted from the source document."""

    location: AutomatedReasoningPolicyStatementLocation


class AutomatedReasoningPolicyAtomicStatementDict(TypedDict):
    id: str
    text: str
    location: AutomatedReasoningPolicyStatementLocationDict
