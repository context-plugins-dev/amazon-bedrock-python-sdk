from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .content_configuration import ContentConfiguration, ContentConfigurationDict


class KinesisResource(SdkBaseModel):
    data_stream_arn: str = Field(alias="dataStreamArn")
    """ARN of the Kinesis Data Stream."""

    content_configurations: list[ContentConfiguration] = Field(alias="contentConfigurations")
    """Content configurations for stream delivery."""


class KinesisResourceDict(TypedDict):
    data_stream_arn: str
    content_configurations: list[ContentConfigurationDict]
