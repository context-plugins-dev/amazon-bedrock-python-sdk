from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_invocation_job_s3_input_data_config import (
    ModelInvocationJobS3InputDataConfig,
    ModelInvocationJobS3InputDataConfigDict,
)


class ModelInvocationJobInputDataConfig(SdkBaseModel):
    """Exactly one member is set."""

    s3_input_data_config: Optional[ModelInvocationJobS3InputDataConfig] = Field(
        default=UNSET, alias="s3InputDataConfig"
    )


class ModelInvocationJobInputDataConfigDict(TypedDict):
    s3_input_data_config: NotRequired[ModelInvocationJobS3InputDataConfigDict]
