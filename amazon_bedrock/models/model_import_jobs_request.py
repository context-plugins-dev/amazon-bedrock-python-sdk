from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_data_source import ModelDataSource, ModelDataSourceDict
from .tag_model import TagModel, TagModelDict
from .vpc_config import VpcConfig, VpcConfigDict


class ModelImportJobsRequest(SdkBaseModel):
    job_name: str = Field(alias="jobName")
    """The name of the import job."""

    imported_model_name: str = Field(alias="importedModelName")
    """The name of the imported model."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the model import job."""

    model_data_source: ModelDataSource = Field(alias="modelDataSource")
    """Exactly one member is set."""

    job_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="jobTags")
    """Tags to attach to this import job."""

    imported_model_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="importedModelTags")
    """Tags to attach to the imported model."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    imported_model_kms_key_id: Optional[str] = Field(default=UNSET, alias="importedModelKmsKeyId")
    """The imported model is encrypted at rest using this key."""


class ModelImportJobsRequestDict(TypedDict):
    job_name: str
    imported_model_name: str
    role_arn: str
    model_data_source: ModelDataSourceDict
    job_tags: NotRequired[list[TagModelDict]]
    imported_model_tags: NotRequired[list[TagModelDict]]
    client_request_token: NotRequired[str]
    vpc_config: NotRequired[VpcConfigDict]
    imported_model_kms_key_id: NotRequired[str]
