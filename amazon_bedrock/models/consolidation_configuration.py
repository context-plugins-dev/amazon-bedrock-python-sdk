from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_consolidation_configuration import CustomConsolidationConfiguration, CustomConsolidationConfigurationDict


class ConsolidationConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    custom_consolidation_configuration: Optional[CustomConsolidationConfiguration] = Field(
        default=UNSET, alias="customConsolidationConfiguration"
    )
    """Exactly one member is set."""


class ConsolidationConfigurationDict(TypedDict):
    custom_consolidation_configuration: NotRequired[CustomConsolidationConfigurationDict]
