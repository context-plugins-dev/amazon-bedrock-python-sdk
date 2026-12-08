from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .inference_connector_source import InferenceConnectorSource, InferenceConnectorSourceDict


class InferenceConnectorTargetConfiguration(SdkBaseModel):
    source: InferenceConnectorSource


class InferenceConnectorTargetConfigurationDict(TypedDict):
    source: InferenceConnectorSourceDict
