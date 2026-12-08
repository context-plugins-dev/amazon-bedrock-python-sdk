from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_record_expiry_specification import (
    BedrockAgentcoreControlRecordExpirySpecification,
    BedrockAgentcoreControlRecordExpirySpecificationDict,
)
from .memory_record_schema import MemoryRecordSchema, MemoryRecordSchemaDict


class UserPreferenceMemoryStrategyInput(SdkBaseModel):
    name: str
    """The name of the user preference memory strategy."""

    description: Optional[str] = UNSET
    """The description of the user preference memory strategy."""

    namespaces: Optional[list[str]] = UNSET
    """This is a legacy parameter, use namespaceTemplates. The namespaces associated with the user preference memory
    strategy."""

    namespace_templates: Optional[list[str]] = Field(default=UNSET, alias="namespaceTemplates")
    """The namespaceTemplates associated with the user preference memory strategy."""

    memory_record_schema: Optional[MemoryRecordSchema] = Field(default=UNSET, alias="memoryRecordSchema")
    record_expiry_specification: Optional[BedrockAgentcoreControlRecordExpirySpecification] = Field(
        default=UNSET, alias="recordExpirySpecification"
    )
    """Exactly one member is set."""


class UserPreferenceMemoryStrategyInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    namespaces: NotRequired[list[str]]
    namespace_templates: NotRequired[list[str]]
    memory_record_schema: NotRequired[MemoryRecordSchemaDict]
    record_expiry_specification: NotRequired[BedrockAgentcoreControlRecordExpirySpecificationDict]
