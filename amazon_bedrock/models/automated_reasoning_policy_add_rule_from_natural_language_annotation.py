from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotation(SdkBaseModel):
    natural_language: str = Field(alias="naturalLanguage")
    """The natural language description of the rule that should be converted into a formal logical expression."""


class AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotationDict(TypedDict):
    natural_language: str
