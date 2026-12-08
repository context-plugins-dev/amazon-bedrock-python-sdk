from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_labeling_configuration import ChannelLabelingConfiguration, ChannelLabelingConfigurationDict
from .speaker_labeling_configuration import SpeakerLabelingConfiguration, SpeakerLabelingConfigurationDict


class TranscriptConfiguration(SdkBaseModel):
    speaker_labeling: Optional[SpeakerLabelingConfiguration] = Field(default=UNSET, alias="speakerLabeling")
    channel_labeling: Optional[ChannelLabelingConfiguration] = Field(default=UNSET, alias="channelLabeling")


class TranscriptConfigurationDict(TypedDict):
    speaker_labeling: NotRequired[SpeakerLabelingConfigurationDict]
    channel_labeling: NotRequired[ChannelLabelingConfigurationDict]
