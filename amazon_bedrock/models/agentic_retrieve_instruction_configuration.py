from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgenticRetrieveInstructionConfiguration(SdkBaseModel):
    retrieval_instruction_id: str = Field(alias="retrievalInstructionId")
    """The identifier of the retrieval instruction. The instruction must exist in the caller's account and its status
    must be ACTIVE."""

    version: Optional[str] = UNSET
    """The version of the retrieval instruction to apply: a version number, or DRAFT for the instruction's current
    reviewed content. When omitted, DRAFT is used. This default is permanent."""


class AgenticRetrieveInstructionConfigurationDict(TypedDict):
    retrieval_instruction_id: str
    version: NotRequired[str]
