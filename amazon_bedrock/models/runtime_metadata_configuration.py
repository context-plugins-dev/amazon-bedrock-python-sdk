from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RuntimeMetadataConfiguration(SdkBaseModel):
    require_mmdsv2: bool = Field(alias="requireMMDSV2")
    """Enables MMDSv2 (microVM Metadata Service Version 2) requirement for the agent runtime. When set to true, the
    runtime microVM will only accept MMDSv2 requests."""


class RuntimeMetadataConfigurationDict(TypedDict):
    require_mmdsv2: bool
