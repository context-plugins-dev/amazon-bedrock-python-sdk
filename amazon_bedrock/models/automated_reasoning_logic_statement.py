from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningLogicStatement(SdkBaseModel):
    logic: str
    """The formal logic representation of the statement using mathematical notation and logical operators."""

    natural_language: Optional[str] = Field(default=UNSET, alias="naturalLanguage")
    """The natural language representation of the logical statement, providing a human-readable interpretation of the
    formal logic."""


class AutomatedReasoningLogicStatementDict(TypedDict):
    logic: str
    natural_language: NotRequired[str]
