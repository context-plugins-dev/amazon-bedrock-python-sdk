from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.application_type import ApplicationTypeOrStr
from .evaluation_config import EvaluationConfig, EvaluationConfigDict
from .evaluation_inference_config import EvaluationInferenceConfig, EvaluationInferenceConfigDict
from .evaluation_output_data_config import EvaluationOutputDataConfig, EvaluationOutputDataConfigDict
from .tag_model import TagModel, TagModelDict


class EvaluationJobsRequest(SdkBaseModel):
    job_name: str = Field(alias="jobName")
    """A name for the evaluation job. Names must unique with your Amazon Web Services account, and your account's Amazon
    Web Services region."""

    job_description: Optional[str] = Field(default=UNSET, alias="jobDescription")
    """A description of the evaluation job."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of an IAM service role that Amazon Bedrock can assume to perform tasks on your
    behalf. To learn more about the required permissions, see Required permissions for model evaluations."""

    customer_encryption_key_id: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyId")
    """Specify your customer managed encryption key Amazon Resource Name (ARN) that will be used to encrypt your
    evaluation job."""

    job_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="jobTags")
    """Tags to attach to the model evaluation job."""

    application_type: Optional[ApplicationTypeOrStr] = Field(default=UNSET, alias="applicationType")
    """Specifies whether the evaluation job is for evaluating a model or evaluating a knowledge base (retrieval and
    response generation)."""

    evaluation_config: EvaluationConfig = Field(alias="evaluationConfig")
    """Exactly one member is set."""

    inference_config: EvaluationInferenceConfig = Field(alias="inferenceConfig")
    """Exactly one member is set."""

    output_data_config: EvaluationOutputDataConfig = Field(alias="outputDataConfig")


class EvaluationJobsRequestDict(TypedDict):
    job_name: str
    job_description: NotRequired[str]
    client_request_token: NotRequired[str]
    role_arn: str
    customer_encryption_key_id: NotRequired[str]
    job_tags: NotRequired[list[TagModelDict]]
    application_type: NotRequired[ApplicationTypeOrStr]
    evaluation_config: EvaluationConfigDict
    inference_config: EvaluationInferenceConfigDict
    output_data_config: EvaluationOutputDataConfigDict
