from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_record_expiry_specification import (
    BedrockAgentcoreControlRecordExpirySpecification,
    BedrockAgentcoreControlRecordExpirySpecificationDict,
)
from .episodic_reflection_configuration_input import (
    EpisodicReflectionConfigurationInput,
    EpisodicReflectionConfigurationInputDict,
)
from .memory_record_schema import MemoryRecordSchema, MemoryRecordSchemaDict


class EpisodicMemoryStrategyInput(SdkBaseModel):
    name: str
    """The name of the episodic memory strategy."""

    description: Optional[str] = UNSET
    """The description of the episodic memory strategy."""

    namespaces: Optional[list[str]] = UNSET
    """This is a legacy parameter, use namespaceTemplates. The namespaces for which to create episodes."""

    namespace_templates: Optional[list[str]] = Field(default=UNSET, alias="namespaceTemplates")
    """The namespaceTemplates for which to create episodes."""

    reflection_configuration: Optional[EpisodicReflectionConfigurationInput] = Field(
        default=UNSET, alias="reflectionConfiguration"
    )
    memory_record_schema: Optional[MemoryRecordSchema] = Field(default=UNSET, alias="memoryRecordSchema")
    record_expiry_specification: Optional[BedrockAgentcoreControlRecordExpirySpecification] = Field(
        default=UNSET, alias="recordExpirySpecification"
    )
    """Exactly one member is set."""


class EpisodicMemoryStrategyInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    namespaces: NotRequired[list[str]]
    namespace_templates: NotRequired[list[str]]
    reflection_configuration: NotRequired[EpisodicReflectionConfigurationInputDict]
    memory_record_schema: NotRequired[MemoryRecordSchemaDict]
    record_expiry_specification: NotRequired[BedrockAgentcoreControlRecordExpirySpecificationDict]
