from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreS3Location(SdkBaseModel):
    bucket: str
    """The name of the Amazon S3 bucket where the resource is stored."""

    prefix: str
    """The name of the Amazon S3 prefix/key where the resource is stored."""

    version_id: Optional[str] = Field(default=UNSET, alias="versionId")
    """The name of the Amazon S3 version ID where the resource is stored (Optional)."""


class BedrockAgentcoreS3LocationDict(TypedDict):
    bucket: str
    prefix: str
    version_id: NotRequired[str]
