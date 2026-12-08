from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consolidation_configuration import ConsolidationConfiguration, ConsolidationConfigurationDict
from .enums.type_amazon_bedrock_memories_api import TypeAmazonBedrockMemoriesApiOrStr
from .extraction_configuration import ExtractionConfiguration, ExtractionConfigurationDict
from .reflection_configuration import ReflectionConfiguration, ReflectionConfigurationDict
from .self_managed_configuration import SelfManagedConfiguration, SelfManagedConfigurationDict


class StrategyConfiguration(SdkBaseModel):
    type_: Optional[TypeAmazonBedrockMemoriesApiOrStr] = Field(default=UNSET, alias="type")
    """The type of override for the strategy configuration."""

    extraction: Optional[ExtractionConfiguration] = UNSET
    """Exactly one member is set."""

    consolidation: Optional[ConsolidationConfiguration] = UNSET
    """Exactly one member is set."""

    reflection: Optional[ReflectionConfiguration] = UNSET
    """Exactly one member is set."""

    self_managed_configuration: Optional[SelfManagedConfiguration] = Field(
        default=UNSET, alias="selfManagedConfiguration"
    )


class StrategyConfigurationDict(TypedDict):
    type_: NotRequired[TypeAmazonBedrockMemoriesApiOrStr]
    extraction: NotRequired[ExtractionConfigurationDict]
    consolidation: NotRequired[ConsolidationConfigurationDict]
    reflection: NotRequired[ReflectionConfigurationDict]
    self_managed_configuration: NotRequired[SelfManagedConfigurationDict]
