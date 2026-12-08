from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_invocation_type import ModelInvocationTypeOrStr
from .model_invocation_job_input_data_config import (
    ModelInvocationJobInputDataConfig,
    ModelInvocationJobInputDataConfigDict,
)
from .model_invocation_job_output_data_config import (
    ModelInvocationJobOutputDataConfig,
    ModelInvocationJobOutputDataConfigDict,
)
from .tag_model import TagModel, TagModelDict
from .vpc_config import VpcConfig, VpcConfigDict


class ModelInvocationJobRequest(SdkBaseModel):
    job_name: str = Field(alias="jobName")
    """A name to give the batch inference job."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the service role with permissions to carry out and manage batch inference. You
    can use the console to create a default service role or follow the steps at Create a service role for batch
    inference."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    model_id: str = Field(alias="modelId")
    """The unique identifier of the foundation model to use for the batch inference job."""

    input_data_config: ModelInvocationJobInputDataConfig = Field(alias="inputDataConfig")
    """Exactly one member is set."""

    output_data_config: ModelInvocationJobOutputDataConfig = Field(alias="outputDataConfig")
    """Exactly one member is set."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")
    timeout_duration_in_hours: Optional[int] = Field(default=UNSET, alias="timeoutDurationInHours")
    """The number of hours after which to force the batch inference job to time out."""

    tags: Optional[list[TagModel]] = UNSET
    """Any tags to associate with the batch inference job. For more information, see Tagging Amazon Bedrock
    resources."""

    model_invocation_type: Optional[ModelInvocationTypeOrStr] = Field(default=UNSET, alias="modelInvocationType")
    """The invocation endpoint for ModelInvocationJob"""


class ModelInvocationJobRequestDict(TypedDict):
    job_name: str
    role_arn: str
    client_request_token: NotRequired[str]
    model_id: str
    input_data_config: ModelInvocationJobInputDataConfigDict
    output_data_config: ModelInvocationJobOutputDataConfigDict
    vpc_config: NotRequired[VpcConfigDict]
    timeout_duration_in_hours: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    model_invocation_type: NotRequired[ModelInvocationTypeOrStr]
