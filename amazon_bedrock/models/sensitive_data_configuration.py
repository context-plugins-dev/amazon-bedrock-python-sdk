from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.detection_mode import DetectionModeOrStr
from .enums.detection_scope import DetectionScopeOrStr
from .pii_entities_configuration import PiiEntitiesConfiguration, PiiEntitiesConfigurationDict


class SensitiveDataConfiguration(SdkBaseModel):
    detection_mode: DetectionModeOrStr = Field(alias="detectionMode")
    """Mode for sensitive data detection"""

    detection_scope: Optional[list[DetectionScopeOrStr]] = Field(default=UNSET, alias="detectionScope")
    """Scope of detection - what types of sensitive data to detect"""

    pii_entities_configuration: Optional[PiiEntitiesConfiguration] = Field(
        default=UNSET, alias="piiEntitiesConfiguration"
    )


class SensitiveDataConfigurationDict(TypedDict):
    detection_mode: DetectionModeOrStr
    detection_scope: NotRequired[list[DetectionScopeOrStr]]
    pii_entities_configuration: NotRequired[PiiEntitiesConfigurationDict]
