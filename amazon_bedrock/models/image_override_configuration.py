from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modality_processing_configuration import ModalityProcessingConfiguration, ModalityProcessingConfigurationDict
from .sensitive_data_configuration import SensitiveDataConfiguration, SensitiveDataConfigurationDict


class ImageOverrideConfiguration(SdkBaseModel):
    modality_processing: Optional[ModalityProcessingConfiguration] = Field(default=UNSET, alias="modalityProcessing")
    sensitive_data_configuration: Optional[SensitiveDataConfiguration] = Field(
        default=UNSET, alias="sensitiveDataConfiguration"
    )


class ImageOverrideConfigurationDict(TypedDict):
    modality_processing: NotRequired[ModalityProcessingConfigurationDict]
    sensitive_data_configuration: NotRequired[SensitiveDataConfigurationDict]
