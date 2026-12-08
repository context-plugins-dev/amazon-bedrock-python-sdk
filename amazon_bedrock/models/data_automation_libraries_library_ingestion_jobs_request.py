from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_tag import BedrockDataAutomationTag, BedrockDataAutomationTagDict
from .enums.operation_type_data_automation_libraries_library_ingestion_jobs_request import (
    OperationTypeDataAutomationLibrariesLibraryIngestionJobsRequestOrStr,
)
from .input_configuration import InputConfiguration, InputConfigurationDict
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict
from .output_configuration import OutputConfiguration, OutputConfigurationDict


class DataAutomationLibrariesLibraryIngestionJobsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Idempotency token"""

    input_configuration: InputConfiguration = Field(alias="inputConfiguration")
    entity_type: Literal["VOCABULARY"] = Field(default="VOCABULARY", alias="entityType")
    """The entity type for which DataAutomationLibraryIngestionJob is being run"""

    operation_type: OperationTypeDataAutomationLibrariesLibraryIngestionJobsRequestOrStr = Field(alias="operationType")
    """The operation to be performed by DataAutomationLibraryIngestionJob"""

    output_configuration: OutputConfiguration = Field(alias="outputConfiguration")
    notification_configuration: Optional[NotificationConfiguration] = Field(
        default=UNSET, alias="notificationConfiguration"
    )
    tags: Optional[list[BedrockDataAutomationTag]] = UNSET
    """List of tags"""


class DataAutomationLibrariesLibraryIngestionJobsRequestDict(TypedDict):
    client_token: NotRequired[str]
    input_configuration: InputConfigurationDict
    entity_type: Literal["VOCABULARY"]
    operation_type: OperationTypeDataAutomationLibrariesLibraryIngestionJobsRequestOrStr
    output_configuration: OutputConfigurationDict
    notification_configuration: NotRequired[NotificationConfigurationDict]
    tags: NotRequired[list[BedrockDataAutomationTagDict]]
