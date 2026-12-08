from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_invocation_job_s3_output_data_config import (
    ModelInvocationJobS3OutputDataConfig,
    ModelInvocationJobS3OutputDataConfigDict,
)


class ModelInvocationJobOutputDataConfig(SdkBaseModel):
    """Exactly one member is set."""

    s3_output_data_config: Optional[ModelInvocationJobS3OutputDataConfig] = Field(
        default=UNSET, alias="s3OutputDataConfig"
    )


class ModelInvocationJobOutputDataConfigDict(TypedDict):
    s3_output_data_config: NotRequired[ModelInvocationJobS3OutputDataConfigDict]
