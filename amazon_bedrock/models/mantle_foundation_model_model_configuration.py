from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MantleFoundationModelModelConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The ARN of the Mantle foundation model."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The Amazon Bedrock project ID used for billing and usage attribution. If you don't specify a value, the service
    uses the default project."""


class MantleFoundationModelModelConfigurationDict(TypedDict):
    model_arn: str
    project_id: NotRequired[str]
