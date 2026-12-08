from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_model_data_source import CustomModelDataSource, CustomModelDataSourceDict
from .model_data_source import ModelDataSource, ModelDataSourceDict
from .tag_model import TagModel, TagModelDict


class CustomModelsCreateCustomModelRequest(SdkBaseModel):
    model_name: str = Field(alias="modelName")
    """A unique name for the custom model."""

    model_source_config: Optional[ModelDataSource] = Field(default=UNSET, alias="modelSourceConfig")
    """Exactly one member is set."""

    custom_model_data_source: Optional[CustomModelDataSource] = Field(default=UNSET, alias="customModelDataSource")
    """Exactly one member is set."""

    model_kms_key_arn: Optional[str] = Field(default=UNSET, alias="modelKmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer managed KMS key to encrypt the custom model. If you don't provide
    a KMS key, Amazon Bedrock uses an Amazon Web Services-managed KMS key to encrypt the model. If you provide a
    customer managed KMS key, your Amazon Bedrock service role must have permissions to use it. For more information see
    Encryption of imported models."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM service role that Amazon Bedrock assumes to perform tasks on your
    behalf. This role must have permissions to access the Amazon S3 bucket containing your model artifacts and the KMS
    key (if specified). For more information, see Setting up an IAM service role for importing models in the Amazon
    Bedrock User Guide. This field is required when you use modelSourceConfig with an Amazon S3 data source. It is not
    required when you use customModelDataSource with a model package ARN, because Amazon Bedrock uses its own
    credentials to access the model artifacts."""

    model_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="modelTags")
    """A list of key-value pairs to associate with the custom model resource. You can use these tags to organize and
    identify your resources. For more information, see Tagging resources in the Amazon Bedrock User Guide."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""


class CustomModelsCreateCustomModelRequestDict(TypedDict):
    model_name: str
    model_source_config: NotRequired[ModelDataSourceDict]
    custom_model_data_source: NotRequired[CustomModelDataSourceDict]
    model_kms_key_arn: NotRequired[str]
    role_arn: NotRequired[str]
    model_tags: NotRequired[list[TagModelDict]]
    client_request_token: NotRequired[str]
