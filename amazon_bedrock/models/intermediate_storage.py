from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agent_s3_location import BedrockAgentS3Location, BedrockAgentS3LocationDict


class IntermediateStorage(SdkBaseModel):
    s3_location: BedrockAgentS3Location = Field(alias="s3Location")


class IntermediateStorageDict(TypedDict):
    s3_location: BedrockAgentS3LocationDict
