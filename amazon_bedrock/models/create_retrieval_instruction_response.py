from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.last_transition_status import LastTransitionStatusOrStr
from .enums.status_amazon_bedrock_retrievalinstructions_api import StatusAmazonBedrockRetrievalinstructionsApiOrStr


class CreateRetrievalInstructionResponse(SdkBaseModel):
    retrieval_instruction_id: str = Field(alias="retrievalInstructionId")
    """The identifier of the newly created retrieval instruction."""

    retrieval_instruction_arn: str = Field(alias="retrievalInstructionArn")
    """The ARN of the newly created retrieval instruction."""

    name: str
    """The name of the retrieval instruction."""

    status: StatusAmazonBedrockRetrievalinstructionsApiOrStr
    """Always INACTIVE on this response. The content review has not run when this call returns, so the resource is not
    yet usable."""

    last_transition_status: LastTransitionStatusOrStr = Field(alias="lastTransitionStatus")
    """Always CREATING on this response. Poll GetRetrievalInstruction until this member is neither CREATING nor
    UPDATING, then read the outcome from it."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """When you created the retrieval instruction."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """When the retrieval instruction was last updated."""


class CreateRetrievalInstructionResponseDict(TypedDict):
    retrieval_instruction_id: str
    retrieval_instruction_arn: str
    name: str
    status: StatusAmazonBedrockRetrievalinstructionsApiOrStr
    last_transition_status: LastTransitionStatusOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
