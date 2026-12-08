from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_language_configuration import AudioLanguageConfiguration, AudioLanguageConfigurationDict
from .modality_processing_configuration import ModalityProcessingConfiguration, ModalityProcessingConfigurationDict
from .sensitive_data_configuration import SensitiveDataConfiguration, SensitiveDataConfigurationDict


class AudioOverrideConfiguration(SdkBaseModel):
    modality_processing: Optional[ModalityProcessingConfiguration] = Field(default=UNSET, alias="modalityProcessing")
    language_configuration: Optional[AudioLanguageConfiguration] = Field(default=UNSET, alias="languageConfiguration")
    sensitive_data_configuration: Optional[SensitiveDataConfiguration] = Field(
        default=UNSET, alias="sensitiveDataConfiguration"
    )


class AudioOverrideConfigurationDict(TypedDict):
    modality_processing: NotRequired[ModalityProcessingConfigurationDict]
    language_configuration: NotRequired[AudioLanguageConfigurationDict]
    sensitive_data_configuration: NotRequired[SensitiveDataConfigurationDict]
