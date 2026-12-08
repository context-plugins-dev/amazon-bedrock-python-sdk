from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.last_transition_status_get_retrieval_instruction_response import (
    LastTransitionStatusGetRetrievalInstructionResponseOrStr,
)
from .enums.status_get_retrieval_instruction_response import StatusGetRetrievalInstructionResponseOrStr
from .retrieval_instruction_content import RetrievalInstructionContent, RetrievalInstructionContentDict
from .retrieval_instruction_failure_reason import (
    RetrievalInstructionFailureReason,
    RetrievalInstructionFailureReasonDict,
)


class GetRetrievalInstructionResponse(SdkBaseModel):
    retrieval_instruction_id: str = Field(alias="retrievalInstructionId")
    """The identifier of the retrieval instruction."""

    retrieval_instruction_arn: str = Field(alias="retrievalInstructionArn")
    """The ARN of the retrieval instruction."""

    name: str
    """The name of the retrieval instruction."""

    status: StatusGetRetrievalInstructionResponseOrStr
    """Specifies whether you can use the instruction. You can resolve only an ACTIVE instruction at retrieval time.
    Monotone: INACTIVE to ACTIVE once, never back. Numbered versions are always ACTIVE."""

    last_transition_status: LastTransitionStatusGetRetrievalInstructionResponseOrStr = Field(
        alias="lastTransitionStatus"
    )
    """The outcome or in-progress state of the most recent create or update. CREATING or UPDATING means the operation is
    still running. Independent of status. Always has a value from the create 202 onward. On a numbered version this is
    always CREATE_SUCCESSFUL: a version is created once, from reviewed content, and is immutable."""

    instruction: Optional[RetrievalInstructionContent] = UNSET
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """When the retrieval instruction was created. On a numbered version, when that version was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """When the retrieval instruction was last updated. Equal to createdAt on a numbered version, which is immutable."""

    description: Optional[str] = UNSET
    """A description of the retrieval instruction. On a numbered version, the description of that version."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The ARN of the customer managed KMS key protecting this content, when one was supplied at create."""

    last_transition_status_reasons: Optional[list[RetrievalInstructionFailureReason]] = Field(
        default=UNSET, alias="lastTransitionStatusReasons"
    )
    """Why the most recent create or update was rejected. One entry for each rejected field, or a single entry when the
    review itself failed. Each entry has a machine-readable code and a message, and names the field when it applies to
    one. The service includes this field only when lastTransitionStatus is CREATE_FAILED or UPDATE_FAILED. Never present
    on a numbered version."""

    version: Optional[str] = UNSET
    """The version this response describes: a version number, or DRAFT."""

    latest_version: Optional[str] = Field(default=UNSET, alias="latestVersion")
    """The largest version number that currently exists for this retrieval instruction, that is, the newest version you
    can retrieve. Present only on a DRAFT read, and only when at least one version exists. Because version numbers are
    never reused, deleting versions can leave gaps: this is the newest existing version, not a count and not the highest
    number ever created."""


class GetRetrievalInstructionResponseDict(TypedDict):
    retrieval_instruction_id: str
    retrieval_instruction_arn: str
    name: str
    status: StatusGetRetrievalInstructionResponseOrStr
    last_transition_status: LastTransitionStatusGetRetrievalInstructionResponseOrStr
    instruction: NotRequired[RetrievalInstructionContentDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    description: NotRequired[str]
    customer_encryption_key_arn: NotRequired[str]
    last_transition_status_reasons: NotRequired[list[RetrievalInstructionFailureReasonDict]]
    version: NotRequired[str]
    latest_version: NotRequired[str]
