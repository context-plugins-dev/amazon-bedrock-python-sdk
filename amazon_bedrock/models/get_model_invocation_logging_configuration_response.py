from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .logging_config import LoggingConfig, LoggingConfigDict


class GetModelInvocationLoggingConfigurationResponse(SdkBaseModel):
    logging_config: Optional[LoggingConfig] = Field(default=UNSET, alias="loggingConfig")


class GetModelInvocationLoggingConfigurationResponseDict(TypedDict):
    logging_config: NotRequired[LoggingConfigDict]
