from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPolicyUpdateTypeValue(SdkBaseModel):
    value: str
    """The current identifier or name of the type value to update."""

    new_value: Optional[str] = Field(default=UNSET, alias="newValue")
    """The new identifier or name for the type value, if you want to rename it."""

    description: Optional[str] = UNSET
    """The new description for the type value, replacing the previous description."""


class AutomatedReasoningPolicyUpdateTypeValueDict(TypedDict):
    value: str
    new_value: NotRequired[str]
    description: NotRequired[str]
