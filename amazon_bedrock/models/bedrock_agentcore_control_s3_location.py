from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlS3Location(SdkBaseModel):
    bucket: str
    """The name of the Amazon S3 bucket. This bucket contains the stored data."""

    prefix: str
    """The prefix for objects in the Amazon S3 bucket. This prefix is added to the object keys to organize the data."""

    version_id: Optional[str] = Field(default=UNSET, alias="versionId")
    """The version ID of the Amazon Amazon S3 object. If not specified, the latest version of the object is used."""


class BedrockAgentcoreControlS3LocationDict(TypedDict):
    bucket: str
    prefix: str
    version_id: NotRequired[str]
