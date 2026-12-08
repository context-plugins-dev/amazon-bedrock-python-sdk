from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_record_schema import MemoryRecordSchema, MemoryRecordSchemaDict


class EpisodicReflectionConfiguration(SdkBaseModel):
    namespaces: Optional[list[str]] = UNSET
    """This is a legacy parameter, use namespaceTemplates. The namespaces for which to create reflections. Can be less
    nested than the episodic namespaces."""

    namespace_templates: Optional[list[str]] = Field(default=UNSET, alias="namespaceTemplates")
    """The namespaceTemplates for which to create reflections. Can be less nested than the episodic namespaces."""

    memory_record_schema: Optional[MemoryRecordSchema] = Field(default=UNSET, alias="memoryRecordSchema")


class EpisodicReflectionConfigurationDict(TypedDict):
    namespaces: NotRequired[list[str]]
    namespace_templates: NotRequired[list[str]]
    memory_record_schema: NotRequired[MemoryRecordSchemaDict]
