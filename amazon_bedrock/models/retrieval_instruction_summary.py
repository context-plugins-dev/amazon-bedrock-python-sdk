from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.last_transition_status_retrieval_instruction_summary import (
    LastTransitionStatusRetrievalInstructionSummaryOrStr,
)
from .enums.status_retrieval_instruction_summary import StatusRetrievalInstructionSummaryOrStr


class RetrievalInstructionSummary(SdkBaseModel):
    retrieval_instruction_id: str = Field(alias="retrievalInstructionId")
    """The identifier of the retrieval instruction."""

    retrieval_instruction_arn: str = Field(alias="retrievalInstructionArn")
    """The ARN of the retrieval instruction."""

    name: str
    """The name of the retrieval instruction."""

    status: StatusRetrievalInstructionSummaryOrStr
    """Whether the instruction can be used. Only ACTIVE is resolvable at retrieval time."""

    last_transition_status: LastTransitionStatusRetrievalInstructionSummaryOrStr = Field(alias="lastTransitionStatus")
    """The outcome or in-progress state of the most recent create or update of the retrieval instruction."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """When you created the retrieval instruction."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """When the retrieval instruction was last updated."""

    description: Optional[str] = UNSET
    """A description of the retrieval instruction."""


class RetrievalInstructionSummaryDict(TypedDict):
    retrieval_instruction_id: str
    retrieval_instruction_arn: str
    name: str
    status: StatusRetrievalInstructionSummaryOrStr
    last_transition_status: LastTransitionStatusRetrievalInstructionSummaryOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    description: NotRequired[str]
