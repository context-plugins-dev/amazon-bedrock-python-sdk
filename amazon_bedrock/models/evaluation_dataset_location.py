from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationDatasetLocation(SdkBaseModel):
    """Exactly one member is set."""

    s3_uri: Optional[str] = Field(default=UNSET, alias="s3Uri")
    """The S3 URI of the S3 bucket specified in the job."""


class EvaluationDatasetLocationDict(TypedDict):
    s3_uri: NotRequired[str]
