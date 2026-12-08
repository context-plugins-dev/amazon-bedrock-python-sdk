from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_s3_location import BedrockAgentS3Location, BedrockAgentS3LocationDict


class SupplementalDataStorageLocation(SdkBaseModel):
    type_: Literal["S3"] = Field(default="S3", alias="type")
    """Specifies the storage service used for this location."""

    s3_location: Optional[BedrockAgentS3Location] = Field(default=UNSET, alias="s3Location")


class SupplementalDataStorageLocationDict(TypedDict):
    type_: Literal["S3"]
    s3_location: NotRequired[BedrockAgentS3LocationDict]
