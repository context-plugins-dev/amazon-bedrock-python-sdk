from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPolicyAddTypeValue(SdkBaseModel):
    value: str
    """The identifier or name of the new value to add to the type."""

    description: Optional[str] = UNSET
    """A description of what this new type value represents and when it should be used."""


class AutomatedReasoningPolicyAddTypeValueDict(TypedDict):
    value: str
    description: NotRequired[str]
