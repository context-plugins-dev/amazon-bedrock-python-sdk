from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_consolidation_configuration_input import (
    CustomConsolidationConfigurationInput,
    CustomConsolidationConfigurationInputDict,
)


class ModifyConsolidationConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    custom_consolidation_configuration: Optional[CustomConsolidationConfigurationInput] = Field(
        default=UNSET, alias="customConsolidationConfiguration"
    )
    """Exactly one member is set."""


class ModifyConsolidationConfigurationDict(TypedDict):
    custom_consolidation_configuration: NotRequired[CustomConsolidationConfigurationInputDict]
