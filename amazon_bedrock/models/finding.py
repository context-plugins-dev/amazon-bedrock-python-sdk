from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_finding import TypeFindingOrStr


class Finding(SdkBaseModel):
    type_: Optional[TypeFindingOrStr] = Field(default=UNSET, alias="type")
    """The type or category of the finding. This classifies the finding as an error, warning, recommendation, or
    informational message to help users understand the severity and nature of the issue."""

    description: Optional[str] = UNSET
    """A human-readable description of the finding. This provides detailed information about the issue, recommendation,
    or validation result to help users understand and address the finding."""


class FindingDict(TypedDict):
    type_: NotRequired[TypeFindingOrStr]
    description: NotRequired[str]
