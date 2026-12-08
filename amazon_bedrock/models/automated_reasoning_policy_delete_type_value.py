from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDeleteTypeValue(SdkBaseModel):
    value: str
    """The identifier or name of the value to remove from the type."""


class AutomatedReasoningPolicyDeleteTypeValueDict(TypedDict):
    value: str
