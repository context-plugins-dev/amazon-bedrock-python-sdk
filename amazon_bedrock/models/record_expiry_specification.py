from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_amazon_bedrock_memoryrecords_api import ActionAmazonBedrockMemoryrecordsApiOrStr


class RecordExpirySpecification(SdkBaseModel):
    """Exactly one member is set."""

    record_expiry_duration_days: Optional[int] = Field(default=UNSET, alias="recordExpiryDurationDays")
    """The duration, in days, after which the records in this request expire. The minimum is 31 days."""

    action: Optional[ActionAmazonBedrockMemoryrecordsApiOrStr] = UNSET
    """The action to apply to the existing record expiry configuration. Set to REMOVE to remove a previously configured
    expiry so that the records no longer expire. This value does not apply when creating records."""


class RecordExpirySpecificationDict(TypedDict):
    record_expiry_duration_days: NotRequired[int]
    action: NotRequired[ActionAmazonBedrockMemoryrecordsApiOrStr]
