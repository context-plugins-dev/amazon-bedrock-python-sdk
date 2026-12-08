from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockFoundationModelModelConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The ARN of the Bedrock foundation model."""


class BedrockFoundationModelModelConfigurationDict(TypedDict):
    model_arn: str
