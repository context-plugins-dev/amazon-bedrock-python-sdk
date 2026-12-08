from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inference_connector_target_configuration import (
    InferenceConnectorTargetConfiguration,
    InferenceConnectorTargetConfigurationDict,
)
from .inference_provider_target_configuration import (
    InferenceProviderTargetConfiguration,
    InferenceProviderTargetConfigurationDict,
)


class InferenceTargetConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    connector: Optional[InferenceConnectorTargetConfiguration] = UNSET
    provider: Optional[InferenceProviderTargetConfiguration] = UNSET


class InferenceTargetConfigurationDict(TypedDict):
    connector: NotRequired[InferenceConnectorTargetConfigurationDict]
    provider: NotRequired[InferenceProviderTargetConfigurationDict]
