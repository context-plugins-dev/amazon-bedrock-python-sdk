from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_record_schema import MemoryRecordSchema, MemoryRecordSchemaDict


class EpisodicReflectionConfigurationInput(SdkBaseModel):
    namespaces: Optional[list[str]] = UNSET
    """This is a legacy parameter, use namespaceTemplates. The namespaces over which to create reflections. Can be less
    nested than episode namespaces."""

    namespace_templates: Optional[list[str]] = Field(default=UNSET, alias="namespaceTemplates")
    """The namespaceTemplates over which to create reflections. Can be less nested than episode namespaces."""

    memory_record_schema: Optional[MemoryRecordSchema] = Field(default=UNSET, alias="memoryRecordSchema")


class EpisodicReflectionConfigurationInputDict(TypedDict):
    namespaces: NotRequired[list[str]]
    namespace_templates: NotRequired[list[str]]
    memory_record_schema: NotRequired[MemoryRecordSchemaDict]
