from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_output_configuration import CustomOutputConfiguration, CustomOutputConfigurationDict
from .data_automation_library_configuration import (
    DataAutomationLibraryConfiguration,
    DataAutomationLibraryConfigurationDict,
)
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.project_stage import ProjectStageOrStr
from .override_configuration import OverrideConfiguration, OverrideConfigurationDict
from .standard_output_configuration import StandardOutputConfiguration, StandardOutputConfigurationDict


class DataAutomationProjectsRequestUpdateDataAutomationProject(SdkBaseModel):
    project_stage: Optional[ProjectStageOrStr] = Field(default=UNSET, alias="projectStage")
    project_description: Optional[str] = Field(default=UNSET, alias="projectDescription")
    standard_output_configuration: StandardOutputConfiguration = Field(alias="standardOutputConfiguration")
    custom_output_configuration: Optional[CustomOutputConfiguration] = Field(
        default=UNSET, alias="customOutputConfiguration"
    )
    override_configuration: Optional[OverrideConfiguration] = Field(default=UNSET, alias="overrideConfiguration")
    data_automation_library_configuration: Optional[DataAutomationLibraryConfiguration] = Field(
        default=UNSET, alias="dataAutomationLibraryConfiguration"
    )
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")


class DataAutomationProjectsRequestUpdateDataAutomationProjectDict(TypedDict):
    project_stage: NotRequired[ProjectStageOrStr]
    project_description: NotRequired[str]
    standard_output_configuration: StandardOutputConfigurationDict
    custom_output_configuration: NotRequired[CustomOutputConfigurationDict]
    override_configuration: NotRequired[OverrideConfigurationDict]
    data_automation_library_configuration: NotRequired[DataAutomationLibraryConfigurationDict]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
