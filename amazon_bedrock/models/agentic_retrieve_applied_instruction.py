from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgenticRetrieveAppliedInstruction(SdkBaseModel):
    id: str
    """The identifier of the retrieval instruction applied."""

    version: Optional[str] = UNSET
    """The version that was applied: a version number, or DRAFT. The service reports this version whenever it reports
    appliedInstruction, including DRAFT when the request did not specify a version."""


class AgenticRetrieveAppliedInstructionDict(TypedDict):
    id: str
    version: NotRequired[str]
