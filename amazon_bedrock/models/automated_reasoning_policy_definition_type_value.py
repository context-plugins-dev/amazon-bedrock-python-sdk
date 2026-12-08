from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPolicyDefinitionTypeValue(SdkBaseModel):
    value: str
    """The actual value or identifier for this type value."""

    description: Optional[str] = UNSET
    """A human-readable description explaining what this type value represents and when it should be used."""


class AutomatedReasoningPolicyDefinitionTypeValueDict(TypedDict):
    value: str
    description: NotRequired[str]
