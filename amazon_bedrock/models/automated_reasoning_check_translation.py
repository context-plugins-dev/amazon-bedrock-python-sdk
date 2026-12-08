from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_check_input_text_reference import (
    AutomatedReasoningCheckInputTextReference,
    AutomatedReasoningCheckInputTextReferenceDict,
)
from .automated_reasoning_logic_statement import AutomatedReasoningLogicStatement, AutomatedReasoningLogicStatementDict


class AutomatedReasoningCheckTranslation(SdkBaseModel):
    premises: Optional[list[AutomatedReasoningLogicStatement]] = UNSET
    """The logical statements that serve as the foundation or assumptions for the claims."""

    claims: list[AutomatedReasoningLogicStatement]
    """The logical statements that are being validated against the premises and policy rules."""

    untranslated_premises: Optional[list[AutomatedReasoningCheckInputTextReference]] = Field(
        default=UNSET, alias="untranslatedPremises"
    )
    """References to portions of the original input text that correspond to the premises but could not be fully
    translated."""

    untranslated_claims: Optional[list[AutomatedReasoningCheckInputTextReference]] = Field(
        default=UNSET, alias="untranslatedClaims"
    )
    """References to portions of the original input text that correspond to the claims but could not be fully
    translated."""

    confidence: float
    """A confidence score between 0 and 1 indicating how certain the system is about the logical translation."""


class AutomatedReasoningCheckTranslationDict(TypedDict):
    premises: NotRequired[list[AutomatedReasoningLogicStatementDict]]
    claims: list[AutomatedReasoningLogicStatementDict]
    untranslated_premises: NotRequired[list[AutomatedReasoningCheckInputTextReferenceDict]]
    untranslated_claims: NotRequired[list[AutomatedReasoningCheckInputTextReferenceDict]]
    confidence: float
