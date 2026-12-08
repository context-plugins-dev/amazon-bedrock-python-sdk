from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailAutomatedReasoningStatement(SdkBaseModel):
    logic: Optional[str] = UNSET
    """The formal logical representation of the statement."""

    natural_language: Optional[str] = Field(default=UNSET, alias="naturalLanguage")
    """The natural language explanation of the logical statement."""


class GuardrailAutomatedReasoningStatementDict(TypedDict):
    logic: NotRequired[str]
    natural_language: NotRequired[str]
