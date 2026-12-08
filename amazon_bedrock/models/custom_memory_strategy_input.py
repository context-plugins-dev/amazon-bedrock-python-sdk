from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_record_expiry_specification import (
    BedrockAgentcoreControlRecordExpirySpecification,
    BedrockAgentcoreControlRecordExpirySpecificationDict,
)
from .custom_configuration_input import CustomConfigurationInput, CustomConfigurationInputDict
from .memory_record_schema import MemoryRecordSchema, MemoryRecordSchemaDict


class CustomMemoryStrategyInput(SdkBaseModel):
    name: str
    """The name of the custom memory strategy."""

    description: Optional[str] = UNSET
    """The description of the custom memory strategy."""

    namespaces: Optional[list[str]] = UNSET
    """This is a legacy parameter, use namespaceTemplates. The namespaces associated with the custom memory strategy."""

    namespace_templates: Optional[list[str]] = Field(default=UNSET, alias="namespaceTemplates")
    """The namespaceTemplates associated with the custom memory strategy."""

    configuration: Optional[CustomConfigurationInput] = UNSET
    """Exactly one member is set."""

    memory_record_schema: Optional[MemoryRecordSchema] = Field(default=UNSET, alias="memoryRecordSchema")
    record_expiry_specification: Optional[BedrockAgentcoreControlRecordExpirySpecification] = Field(
        default=UNSET, alias="recordExpirySpecification"
    )
    """Exactly one member is set."""


class CustomMemoryStrategyInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    namespaces: NotRequired[list[str]]
    namespace_templates: NotRequired[list[str]]
    configuration: NotRequired[CustomConfigurationInputDict]
    memory_record_schema: NotRequired[MemoryRecordSchemaDict]
    record_expiry_specification: NotRequired[BedrockAgentcoreControlRecordExpirySpecificationDict]
