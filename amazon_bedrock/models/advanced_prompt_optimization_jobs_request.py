from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_prompt_optimization_input_config import (
    AdvancedPromptOptimizationInputConfig,
    AdvancedPromptOptimizationInputConfigDict,
)
from .advanced_prompt_optimization_output_config import (
    AdvancedPromptOptimizationOutputConfig,
    AdvancedPromptOptimizationOutputConfigDict,
)
from .model_configuration import ModelConfiguration, ModelConfigurationDict
from .tag_model import TagModel, TagModelDict


class AdvancedPromptOptimizationJobsRequest(SdkBaseModel):
    job_name: str = Field(alias="jobName")
    """A name for the advanced prompt optimization job."""

    job_description: Optional[str] = Field(default=UNSET, alias="jobDescription")
    """A description of the advanced prompt optimization job."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request but does not return an error."""

    input_config: AdvancedPromptOptimizationInputConfig = Field(alias="inputConfig")
    output_config: AdvancedPromptOptimizationOutputConfig = Field(alias="outputConfig")
    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used for encrypting the output data. If not specified, the output
    is encrypted with an Amazon-owned KMS key."""

    tags: Optional[list[TagModel]] = UNSET
    """Tags to associate with the advanced prompt optimization job."""

    model_configurations: list[ModelConfiguration] = Field(alias="modelConfigurations")
    """A list of model configurations specifying the target models for prompt optimization. You can specify up to 5
    models."""


class AdvancedPromptOptimizationJobsRequestDict(TypedDict):
    job_name: str
    job_description: NotRequired[str]
    client_token: NotRequired[str]
    input_config: AdvancedPromptOptimizationInputConfigDict
    output_config: AdvancedPromptOptimizationOutputConfigDict
    encryption_key_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    model_configurations: list[ModelConfigurationDict]
