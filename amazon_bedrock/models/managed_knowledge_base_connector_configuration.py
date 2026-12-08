from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deletion_protection_configuration import DeletionProtectionConfiguration, DeletionProtectionConfigurationDict
from .media_extraction_configuration import MediaExtractionConfiguration, MediaExtractionConfigurationDict
from .sync_schedule import SyncSchedule, SyncScheduleDict


class ManagedKnowledgeBaseConnectorConfiguration(SdkBaseModel):
    deletion_protection_configuration: Optional[DeletionProtectionConfiguration] = Field(
        default=UNSET, alias="deletionProtectionConfiguration"
    )
    media_extraction_configuration: Optional[MediaExtractionConfiguration] = Field(
        default=UNSET, alias="mediaExtractionConfiguration"
    )
    connector_parameters: Optional[dict[str, Any]] = Field(default=UNSET, alias="connectorParameters")
    """Connector-specific parameters. For more information, see Connect a data source."""

    sync_schedule: Optional[SyncSchedule] = Field(default=UNSET, alias="syncSchedule")
    """Exactly one member is set."""


class ManagedKnowledgeBaseConnectorConfigurationDict(TypedDict):
    deletion_protection_configuration: NotRequired[DeletionProtectionConfigurationDict]
    media_extraction_configuration: NotRequired[MediaExtractionConfigurationDict]
    connector_parameters: NotRequired[dict[str, Any]]
    sync_schedule: NotRequired[SyncScheduleDict]
