from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_foundation_models_api import StatusAmazonBedrockFoundationModelsApiOrStr


class FoundationModelLifecycle(SdkBaseModel):
    status: StatusAmazonBedrockFoundationModelsApiOrStr
    """Specifies whether a model version is available (ACTIVE) or deprecated (LEGACY."""

    start_of_life_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startOfLifeTime")
    """Launch time when the model first becomes available"""

    end_of_life_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endOfLifeTime")
    """Time when the model is no longer available for use"""

    legacy_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="legacyTime")
    """Time when the model enters legacy state. Models in legacy state can still be used, but users should plan to
    transition to an Active model before the end of life time"""

    public_extended_access_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="publicExtendedAccessTime")
    """Public extended access portion of the legacy period, when users should expect higher pricing"""


class FoundationModelLifecycleDict(TypedDict):
    status: StatusAmazonBedrockFoundationModelsApiOrStr
    start_of_life_time: NotRequired[RFC3339DateTime]
    end_of_life_time: NotRequired[RFC3339DateTime]
    legacy_time: NotRequired[RFC3339DateTime]
    public_extended_access_time: NotRequired[RFC3339DateTime]
