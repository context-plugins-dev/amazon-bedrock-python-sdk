from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentS3Location(SdkBaseModel):
    uri: str
    """The location's URI. For example, s3://my-bucket/chunk-processor/."""


class BedrockAgentS3LocationDict(TypedDict):
    uri: str
