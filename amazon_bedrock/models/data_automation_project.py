from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .custom_output_configuration import CustomOutputConfiguration, CustomOutputConfigurationDict
from .data_automation_library_configuration import (
    DataAutomationLibraryConfiguration,
    DataAutomationLibraryConfigurationDict,
)
from .enums.project_stage import ProjectStageOrStr
from .enums.project_type import ProjectTypeOrStr
from .enums.status_amazon_bedrock_data_automation_projects_api import StatusAmazonBedrockDataAutomationProjectsApiOrStr
from .override_configuration import OverrideConfiguration, OverrideConfigurationDict
from .standard_output_configuration import StandardOutputConfiguration, StandardOutputConfigurationDict


class DataAutomationProject(SdkBaseModel):
    project_arn: str = Field(alias="projectArn")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    last_modified_time: RFC3339DateTime = Field(alias="lastModifiedTime")
    project_name: str = Field(alias="projectName")
    project_stage: Optional[ProjectStageOrStr] = Field(default=UNSET, alias="projectStage")
    project_type: Optional[ProjectTypeOrStr] = Field(default=UNSET, alias="projectType")
    project_description: Optional[str] = Field(default=UNSET, alias="projectDescription")
    standard_output_configuration: Optional[StandardOutputConfiguration] = Field(
        default=UNSET, alias="standardOutputConfiguration"
    )
    custom_output_configuration: Optional[CustomOutputConfiguration] = Field(
        default=UNSET, alias="customOutputConfiguration"
    )
    override_configuration: Optional[OverrideConfiguration] = Field(default=UNSET, alias="overrideConfiguration")
    data_automation_library_configuration: Optional[DataAutomationLibraryConfiguration] = Field(
        default=UNSET, alias="dataAutomationLibraryConfiguration"
    )
    status: StatusAmazonBedrockDataAutomationProjectsApiOrStr
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    kms_encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="kmsEncryptionContext")


class DataAutomationProjectDict(TypedDict):
    project_arn: str
    creation_time: RFC3339DateTime
    last_modified_time: RFC3339DateTime
    project_name: str
    project_stage: NotRequired[ProjectStageOrStr]
    project_type: NotRequired[ProjectTypeOrStr]
    project_description: NotRequired[str]
    standard_output_configuration: NotRequired[StandardOutputConfigurationDict]
    custom_output_configuration: NotRequired[CustomOutputConfigurationDict]
    override_configuration: NotRequired[OverrideConfigurationDict]
    data_automation_library_configuration: NotRequired[DataAutomationLibraryConfigurationDict]
    status: StatusAmazonBedrockDataAutomationProjectsApiOrStr
    kms_key_id: NotRequired[str]
    kms_encryption_context: NotRequired[dict[str, str]]
