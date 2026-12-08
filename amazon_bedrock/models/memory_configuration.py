from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enabled_memory_type import EnabledMemoryTypeOrStr
from .session_summary_configuration import SessionSummaryConfiguration, SessionSummaryConfigurationDict


class MemoryConfiguration(SdkBaseModel):
    enabled_memory_types: list[EnabledMemoryTypeOrStr] = Field(alias="enabledMemoryTypes")
    """The type of memory that is stored."""

    storage_days: Optional[int] = Field(default=UNSET, alias="storageDays")
    """The number of days the agent is configured to retain the conversational context."""

    session_summary_configuration: Optional[SessionSummaryConfiguration] = Field(
        default=UNSET, alias="sessionSummaryConfiguration"
    )


class MemoryConfigurationDict(TypedDict):
    enabled_memory_types: list[EnabledMemoryTypeOrStr]
    storage_days: NotRequired[int]
    session_summary_configuration: NotRequired[SessionSummaryConfigurationDict]
