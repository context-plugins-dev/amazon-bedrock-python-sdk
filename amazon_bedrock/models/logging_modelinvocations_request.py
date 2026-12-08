from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .logging_config import LoggingConfig, LoggingConfigDict


class LoggingModelinvocationsRequest(SdkBaseModel):
    logging_config: LoggingConfig = Field(alias="loggingConfig")


class LoggingModelinvocationsRequestDict(TypedDict):
    logging_config: LoggingConfigDict
