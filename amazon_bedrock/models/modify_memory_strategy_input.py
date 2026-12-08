from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_record_expiry_specification_amazon_bedrock_operations_api import (
    BedrockAgentcoreControlRecordExpirySpecificationAmazonBedrockOperationsApi,
    BedrockAgentcoreControlRecordExpirySpecificationAmazonBedrockOperationsApiDict,
)
from .memory_record_schema import MemoryRecordSchema, MemoryRecordSchemaDict
from .modify_strategy_configuration import ModifyStrategyConfiguration, ModifyStrategyConfigurationDict


class ModifyMemoryStrategyInput(SdkBaseModel):
    memory_strategy_id: str = Field(alias="memoryStrategyId")
    """The unique identifier of the memory strategy to modify."""

    description: Optional[str] = UNSET
    """The updated description of the memory strategy."""

    namespaces: Optional[list[str]] = UNSET
    """This is a legacy parameter, use namespaceTemplates. The updated namespaces for the memory strategy."""

    namespace_templates: Optional[list[str]] = Field(default=UNSET, alias="namespaceTemplates")
    """The updated namespaceTemplates for the memory strategy."""

    configuration: Optional[ModifyStrategyConfiguration] = UNSET
    memory_record_schema: Optional[MemoryRecordSchema] = Field(default=UNSET, alias="memoryRecordSchema")
    record_expiry_specification: Optional[
        BedrockAgentcoreControlRecordExpirySpecificationAmazonBedrockOperationsApi
    ] = Field(default=UNSET, alias="recordExpirySpecification")
    """Exactly one member is set."""


class ModifyMemoryStrategyInputDict(TypedDict):
    memory_strategy_id: str
    description: NotRequired[str]
    namespaces: NotRequired[list[str]]
    namespace_templates: NotRequired[list[str]]
    configuration: NotRequired[ModifyStrategyConfigurationDict]
    memory_record_schema: NotRequired[MemoryRecordSchemaDict]
    record_expiry_specification: NotRequired[
        BedrockAgentcoreControlRecordExpirySpecificationAmazonBedrockOperationsApiDict
    ]
