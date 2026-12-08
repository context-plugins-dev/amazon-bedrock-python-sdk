from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invocation_logs_config import InvocationLogsConfig, InvocationLogsConfigDict


class TrainingDataConfig(SdkBaseModel):
    s3_uri: Optional[str] = Field(default=UNSET, alias="s3Uri")
    """The S3 URI where the training data is stored."""

    invocation_logs_config: Optional[InvocationLogsConfig] = Field(default=UNSET, alias="invocationLogsConfig")


class TrainingDataConfigDict(TypedDict):
    s3_uri: NotRequired[str]
    invocation_logs_config: NotRequired[InvocationLogsConfigDict]
