from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_consolidation_configuration import ModifyConsolidationConfiguration, ModifyConsolidationConfigurationDict
from .modify_extraction_configuration import ModifyExtractionConfiguration, ModifyExtractionConfigurationDict
from .modify_reflection_configuration import ModifyReflectionConfiguration, ModifyReflectionConfigurationDict
from .modify_self_managed_configuration import ModifySelfManagedConfiguration, ModifySelfManagedConfigurationDict


class ModifyStrategyConfiguration(SdkBaseModel):
    extraction: Optional[ModifyExtractionConfiguration] = UNSET
    """Exactly one member is set."""

    consolidation: Optional[ModifyConsolidationConfiguration] = UNSET
    """Exactly one member is set."""

    reflection: Optional[ModifyReflectionConfiguration] = UNSET
    """Exactly one member is set."""

    self_managed_configuration: Optional[ModifySelfManagedConfiguration] = Field(
        default=UNSET, alias="selfManagedConfiguration"
    )


class ModifyStrategyConfigurationDict(TypedDict):
    extraction: NotRequired[ModifyExtractionConfigurationDict]
    consolidation: NotRequired[ModifyConsolidationConfigurationDict]
    reflection: NotRequired[ModifyReflectionConfigurationDict]
    self_managed_configuration: NotRequired[ModifySelfManagedConfigurationDict]
