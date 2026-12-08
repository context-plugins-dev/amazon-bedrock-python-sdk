from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_output_config import CloudWatchOutputConfig, CloudWatchOutputConfigDict


class BedrockAgentcoreOutputConfig(SdkBaseModel):
    """Exactly one member is set."""

    cloud_watch_config: Optional[CloudWatchOutputConfig] = Field(default=UNSET, alias="cloudWatchConfig")


class BedrockAgentcoreOutputConfigDict(TypedDict):
    cloud_watch_config: NotRequired[CloudWatchOutputConfigDict]
