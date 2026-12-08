from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .async_invoke_s3_output_data_config import AsyncInvokeS3OutputDataConfig, AsyncInvokeS3OutputDataConfigDict


class AsyncInvokeOutputDataConfig(SdkBaseModel):
    """Exactly one member is set."""

    s3_output_data_config: Optional[AsyncInvokeS3OutputDataConfig] = Field(default=UNSET, alias="s3OutputDataConfig")


class AsyncInvokeOutputDataConfigDict(TypedDict):
    s3_output_data_config: NotRequired[AsyncInvokeS3OutputDataConfigDict]
