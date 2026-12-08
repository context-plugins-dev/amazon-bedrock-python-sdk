from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_tag import BedrockDataAutomationTag, BedrockDataAutomationTagDict
from .custom_output_configuration import CustomOutputConfiguration, CustomOutputConfigurationDict
from .data_automation_library_configuration import (
    DataAutomationLibraryConfiguration,
    DataAutomationLibraryConfigurationDict,
)
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.project_stage import ProjectStageOrStr
from .enums.project_type import ProjectTypeOrStr
from .override_configuration import OverrideConfiguration, OverrideConfigurationDict
from .standard_output_configuration import StandardOutputConfiguration, StandardOutputConfigurationDict


class DataAutomationProjectsRequest(SdkBaseModel):
    project_name: str = Field(alias="projectName")
    project_description: Optional[str] = Field(default=UNSET, alias="projectDescription")
    project_stage: Optional[ProjectStageOrStr] = Field(default=UNSET, alias="projectStage")
    project_type: Optional[ProjectTypeOrStr] = Field(default=UNSET, alias="projectType")
    standard_output_configuration: StandardOutputConfiguration = Field(alias="standardOutputConfiguration")
    custom_output_configuration: Optional[CustomOutputConfiguration] = Field(
        default=UNSET, alias="customOutputConfiguration"
    )
    override_configuration: Optional[OverrideConfiguration] = Field(default=UNSET, alias="overrideConfiguration")
    data_automation_library_configuration: Optional[DataAutomationLibraryConfiguration] = Field(
        default=UNSET, alias="dataAutomationLibraryConfiguration"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")
    tags: Optional[list[BedrockDataAutomationTag]] = UNSET


class DataAutomationProjectsRequestDict(TypedDict):
    project_name: str
    project_description: NotRequired[str]
    project_stage: NotRequired[ProjectStageOrStr]
    project_type: NotRequired[ProjectTypeOrStr]
    standard_output_configuration: StandardOutputConfigurationDict
    custom_output_configuration: NotRequired[CustomOutputConfigurationDict]
    override_configuration: NotRequired[OverrideConfigurationDict]
    data_automation_library_configuration: NotRequired[DataAutomationLibraryConfigurationDict]
    client_token: NotRequired[str]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    tags: NotRequired[list[BedrockDataAutomationTagDict]]
