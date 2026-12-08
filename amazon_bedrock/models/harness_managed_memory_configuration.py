from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.strategy_harness_managed_memory_configuration import StrategyHarnessManagedMemoryConfigurationOrStr


class HarnessManagedMemoryConfiguration(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the managed AgentCore Memory resource. Read-only on Get, ignored on Create/Update input."""

    strategies: Optional[list[StrategyHarnessManagedMemoryConfigurationOrStr]] = UNSET
    """Strategy types to enable. Defaults to [SEMANTIC, SUMMARIZATION]."""

    event_expiry_duration: Optional[int] = Field(default=UNSET, alias="eventExpiryDuration")
    """Event retention in days. Defaults to 30."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """Customer-managed KMS key. Defaults to Amazon Web Services-owned key. Not updatable after creation."""


class HarnessManagedMemoryConfigurationDict(TypedDict):
    arn: NotRequired[str]
    strategies: NotRequired[list[StrategyHarnessManagedMemoryConfigurationOrStr]]
    event_expiry_duration: NotRequired[int]
    encryption_key_arn: NotRequired[str]
