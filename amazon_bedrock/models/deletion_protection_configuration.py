from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deletion_protection_status import DeletionProtectionStatusOrStr


class DeletionProtectionConfiguration(SdkBaseModel):
    deletion_protection_status: DeletionProtectionStatusOrStr = Field(alias="deletionProtectionStatus")
    """Enable or disable deletion protection for the connector."""

    deletion_protection_threshold: Optional[int] = Field(default=UNSET, alias="deletionProtectionThreshold")
    """The threshold is the maximum percentage of documents that a sync job can delete from your index. If a sync would
    delete more than this percentage, the sync skips its delete phase, leaving your indexed documents in place. Not
    supported for the Custom connector."""


class DeletionProtectionConfigurationDict(TypedDict):
    deletion_protection_status: DeletionProtectionStatusOrStr
    deletion_protection_threshold: NotRequired[int]
