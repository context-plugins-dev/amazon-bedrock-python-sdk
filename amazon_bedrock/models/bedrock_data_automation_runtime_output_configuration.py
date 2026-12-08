from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockDataAutomationRuntimeOutputConfiguration(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """S3 uri."""


class BedrockDataAutomationRuntimeOutputConfigurationDict(TypedDict):
    s3_uri: str
