from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRetrievalInstructionResponse(SdkBaseModel):
    retrieval_instruction_id: str = Field(alias="retrievalInstructionId")
    """The identifier of the deleted retrieval instruction."""

    retrieval_instruction_arn: str = Field(alias="retrievalInstructionArn")
    """The ARN of the retrieval instruction."""

    version: Optional[str] = UNSET
    """The version that you deleted. Absent when you deleted the whole retrieval instruction."""


class DeleteRetrievalInstructionResponseDict(TypedDict):
    retrieval_instruction_id: str
    retrieval_instruction_arn: str
    version: NotRequired[str]
