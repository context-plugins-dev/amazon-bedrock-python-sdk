from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentRuntimeS3Location(SdkBaseModel):
    uri: str
    """The path to the Amazon S3 bucket where the image is stored."""


class BedrockAgentRuntimeS3LocationDict(TypedDict):
    uri: str
