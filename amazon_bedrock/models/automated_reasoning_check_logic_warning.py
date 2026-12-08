from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_logic_statement import AutomatedReasoningLogicStatement, AutomatedReasoningLogicStatementDict
from .enums.type_alwaysfalse import TypeAlwaysfalseOrStr


class AutomatedReasoningCheckLogicWarning(SdkBaseModel):
    type_: Optional[TypeAlwaysfalseOrStr] = Field(default=UNSET, alias="type")
    """The category of the detected logical issue, such as statements that are always true or always false."""

    premises: Optional[list[AutomatedReasoningLogicStatement]] = UNSET
    """The logical statements that serve as premises under which the claims are validated."""

    claims: Optional[list[AutomatedReasoningLogicStatement]] = UNSET
    """The logical statements that are validated while assuming the policy and premises."""


class AutomatedReasoningCheckLogicWarningDict(TypedDict):
    type_: NotRequired[TypeAlwaysfalseOrStr]
    premises: NotRequired[list[AutomatedReasoningLogicStatementDict]]
    claims: NotRequired[list[AutomatedReasoningLogicStatementDict]]
