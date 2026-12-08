from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdvancedPromptOptimizationOutputConfig(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The S3 URI prefix where the optimization results will be written."""


class AdvancedPromptOptimizationOutputConfigDict(TypedDict):
    s3_uri: str
