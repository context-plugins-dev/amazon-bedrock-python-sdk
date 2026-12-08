from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status_amazon_bedrock_library_ingestion_jobs_api import (
    JobStatusAmazonBedrockLibraryIngestionJobsApiOrStr,
)
from .enums.operation_type import OperationTypeOrStr
from .output_configuration import OutputConfiguration, OutputConfigurationDict


class DataAutomationLibraryIngestionJob(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """ARN of the DataAutomationLibraryIngestionJob"""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """Timestamp when the DataAutomationLibraryIngestionJob was created"""

    entity_type: Literal["VOCABULARY"] = Field(default="VOCABULARY", alias="entityType")
    """The entity type associated with DataAutomationLibraryIngestionJob"""

    operation_type: OperationTypeOrStr = Field(alias="operationType")
    """The operation associated with DataAutomationLibraryIngestionJob"""

    job_status: JobStatusAmazonBedrockLibraryIngestionJobsApiOrStr = Field(alias="jobStatus")
    """The status of the DataAutomationLibraryIngestionJob"""

    output_configuration: OutputConfiguration = Field(alias="outputConfiguration")
    completion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completionTime")
    """Timestamp when the DataAutomationLibraryIngestionJob was completed"""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error message"""

    error_type: Optional[str] = Field(default=UNSET, alias="errorType")
    """Error type"""


class DataAutomationLibraryIngestionJobDict(TypedDict):
    job_arn: str
    creation_time: RFC3339DateTime
    entity_type: Literal["VOCABULARY"]
    operation_type: OperationTypeOrStr
    job_status: JobStatusAmazonBedrockLibraryIngestionJobsApiOrStr
    output_configuration: OutputConfigurationDict
    completion_time: NotRequired[RFC3339DateTime]
    error_message: NotRequired[str]
    error_type: NotRequired[str]
