from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdvancedPromptOptimizationInputConfig(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The S3 URI of the JSONL input file containing prompt templates and evaluation samples."""


class AdvancedPromptOptimizationInputConfigDict(TypedDict):
    s3_uri: str
