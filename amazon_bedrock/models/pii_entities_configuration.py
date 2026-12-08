from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.pii_entity_type import PiiEntityTypeOrStr
from .enums.redaction_mask_mode import RedactionMaskModeOrStr


class PiiEntitiesConfiguration(SdkBaseModel):
    pii_entity_types: Optional[list[PiiEntityTypeOrStr]] = Field(default=UNSET, alias="piiEntityTypes")
    """Types of PII entities to detect"""

    redaction_mask_mode: Optional[RedactionMaskModeOrStr] = Field(default=UNSET, alias="redactionMaskMode")
    """Mode for redacting detected PII"""


class PiiEntitiesConfigurationDict(TypedDict):
    pii_entity_types: NotRequired[list[PiiEntityTypeOrStr]]
    redaction_mask_mode: NotRequired[RedactionMaskModeOrStr]
