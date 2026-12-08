from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PromptFlowNodeResourceConfiguration(SdkBaseModel):
    prompt_arn: str = Field(alias="promptArn")
    """The Amazon Resource Name (ARN) of the prompt from Prompt management."""


class PromptFlowNodeResourceConfigurationDict(TypedDict):
    prompt_arn: str
