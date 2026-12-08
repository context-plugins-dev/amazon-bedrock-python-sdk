from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_override_configuration import AudioOverrideConfiguration, AudioOverrideConfigurationDict
from .document_override_configuration import DocumentOverrideConfiguration, DocumentOverrideConfigurationDict
from .image_override_configuration import ImageOverrideConfiguration, ImageOverrideConfigurationDict
from .modality_routing_configuration import ModalityRoutingConfiguration, ModalityRoutingConfigurationDict
from .video_override_configuration import VideoOverrideConfiguration, VideoOverrideConfigurationDict


class OverrideConfiguration(SdkBaseModel):
    document: Optional[DocumentOverrideConfiguration] = UNSET
    image: Optional[ImageOverrideConfiguration] = UNSET
    video: Optional[VideoOverrideConfiguration] = UNSET
    audio: Optional[AudioOverrideConfiguration] = UNSET
    modality_routing: Optional[ModalityRoutingConfiguration] = Field(default=UNSET, alias="modalityRouting")


class OverrideConfigurationDict(TypedDict):
    document: NotRequired[DocumentOverrideConfigurationDict]
    image: NotRequired[ImageOverrideConfigurationDict]
    video: NotRequired[VideoOverrideConfigurationDict]
    audio: NotRequired[AudioOverrideConfigurationDict]
    modality_routing: NotRequired[ModalityRoutingConfigurationDict]
