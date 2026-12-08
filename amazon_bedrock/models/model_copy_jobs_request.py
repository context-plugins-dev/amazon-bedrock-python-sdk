from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ModelCopyJobsRequest(SdkBaseModel):
    source_model_arn: str = Field(alias="sourceModelArn")
    """The Amazon Resource Name (ARN) of the model to be copied."""

    target_model_name: str = Field(alias="targetModelName")
    """A name for the copied model."""

    model_kms_key_id: Optional[str] = Field(default=UNSET, alias="modelKmsKeyId")
    """The ARN of the KMS key that you use to encrypt the model copy."""

    target_model_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="targetModelTags")
    """Tags to associate with the target model. For more information, see Tag resources in the Amazon Bedrock User
    Guide."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""


class ModelCopyJobsRequestDict(TypedDict):
    source_model_arn: str
    target_model_name: str
    model_kms_key_id: NotRequired[str]
    target_model_tags: NotRequired[list[TagModelDict]]
    client_request_token: NotRequired[str]
