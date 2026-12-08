from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_configuration import PromptConfiguration, PromptConfigurationDict


class PromptOverrideConfiguration(SdkBaseModel):
    prompt_configurations: list[PromptConfiguration] = Field(alias="promptConfigurations")
    """Contains configurations to override a prompt template in one part of an agent sequence. For more information, see
    Advanced prompts."""

    override_lambda: Optional[str] = Field(default=UNSET, alias="overrideLambda")
    """The ARN of the Lambda function to use when parsing the raw foundation model output in parts of the agent
    sequence. If you specify this field, at least one of the promptConfigurations must contain a parserMode value that
    is set to OVERRIDDEN. For more information, see Parser Lambda function in Amazon Bedrock Agents."""


class PromptOverrideConfigurationDict(TypedDict):
    prompt_configurations: list[PromptConfigurationDict]
    override_lambda: NotRequired[str]
