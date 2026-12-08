from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateRetrievalInstructionVersionResponse(SdkBaseModel):
    retrieval_instruction_id: str = Field(alias="retrievalInstructionId")
    """The identifier of the retrieval instruction."""

    retrieval_instruction_arn: str = Field(alias="retrievalInstructionArn")
    """The ARN of the retrieval instruction. Versions do not have their own ARN."""

    version: str
    """The number of the version created. Versions are numbered from 1 and allocated monotonically; a number is never
    reused, even after the version is deleted."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """When this version was created."""

    description: Optional[str] = UNSET
    """The description of this version, when one was supplied."""


class CreateRetrievalInstructionVersionResponseDict(TypedDict):
    retrieval_instruction_id: str
    retrieval_instruction_arn: str
    version: str
    created_at: RFC3339DateTime
    description: NotRequired[str]
