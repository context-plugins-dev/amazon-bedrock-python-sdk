from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_input_text_reference import (
    GuardrailAutomatedReasoningInputTextReference,
    GuardrailAutomatedReasoningInputTextReferenceDict,
)
from .guardrail_automated_reasoning_statement import (
    GuardrailAutomatedReasoningStatement,
    GuardrailAutomatedReasoningStatementDict,
)


class GuardrailAutomatedReasoningTranslation(SdkBaseModel):
    premises: Optional[list[GuardrailAutomatedReasoningStatement]] = UNSET
    """The logical statements that serve as the foundation or assumptions for the claims."""

    claims: Optional[list[GuardrailAutomatedReasoningStatement]] = UNSET
    """The logical statements that are being validated against the premises and policy rules."""

    untranslated_premises: Optional[list[GuardrailAutomatedReasoningInputTextReference]] = Field(
        default=UNSET, alias="untranslatedPremises"
    )
    """References to portions of the original input text that correspond to the premises but could not be fully
    translated."""

    untranslated_claims: Optional[list[GuardrailAutomatedReasoningInputTextReference]] = Field(
        default=UNSET, alias="untranslatedClaims"
    )
    """References to portions of the original input text that correspond to the claims but could not be fully
    translated."""

    confidence: Optional[float] = UNSET
    """A confidence score between 0 and 1 indicating how certain the system is about the logical translation."""


class GuardrailAutomatedReasoningTranslationDict(TypedDict):
    premises: NotRequired[list[GuardrailAutomatedReasoningStatementDict]]
    claims: NotRequired[list[GuardrailAutomatedReasoningStatementDict]]
    untranslated_premises: NotRequired[list[GuardrailAutomatedReasoningInputTextReferenceDict]]
    untranslated_claims: NotRequired[list[GuardrailAutomatedReasoningInputTextReferenceDict]]
    confidence: NotRequired[float]
