from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.last_transition_status_update_retrieval_instruction_response import (
    LastTransitionStatusUpdateRetrievalInstructionResponseOrStr,
)
from .enums.status_update_retrieval_instruction_response import StatusUpdateRetrievalInstructionResponseOrStr


class UpdateRetrievalInstructionResponse(SdkBaseModel):
    retrieval_instruction_id: str = Field(alias="retrievalInstructionId")
    """The identifier of the retrieval instruction."""

    retrieval_instruction_arn: str = Field(alias="retrievalInstructionArn")
    """The ARN of the retrieval instruction."""

    name: str
    """The name of the retrieval instruction."""

    status: StatusUpdateRetrievalInstructionResponseOrStr
    """Whether the instruction can be used. An update never lowers status. Unchanged from the previous value on this
    response."""

    last_transition_status: LastTransitionStatusUpdateRetrievalInstructionResponseOrStr = Field(
        alias="lastTransitionStatus"
    )
    """Always UPDATING on this response. Poll GetRetrievalInstruction until this member is neither CREATING nor
    UPDATING, then read the outcome from it."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """When you created the retrieval instruction."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """When the retrieval instruction was last updated."""


class UpdateRetrievalInstructionResponseDict(TypedDict):
    retrieval_instruction_id: str
    retrieval_instruction_arn: str
    name: str
    status: StatusUpdateRetrievalInstructionResponseOrStr
    last_transition_status: LastTransitionStatusUpdateRetrievalInstructionResponseOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
