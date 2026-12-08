from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_record_schema import MemoryRecordSchema, MemoryRecordSchemaDict


class EpisodicOverrideReflectionConfigurationInput(SdkBaseModel):
    append_to_prompt: str = Field(alias="appendToPrompt")
    """The text to append to the prompt for reflection step of the episodic memory strategy."""

    model_id: str = Field(alias="modelId")
    """The model ID to use for the reflection step of the episodic memory strategy."""

    namespaces: Optional[list[str]] = UNSET
    """This is a legacy parameter, use namespaceTemplates. The namespaces to use for episodic reflection. Can be less
    nested than the episodic namespaces."""

    namespace_templates: Optional[list[str]] = Field(default=UNSET, alias="namespaceTemplates")
    """The namespaceTemplates to use for episodic reflection. Can be less nested than the episodic namespaces."""

    memory_record_schema: Optional[MemoryRecordSchema] = Field(default=UNSET, alias="memoryRecordSchema")


class EpisodicOverrideReflectionConfigurationInputDict(TypedDict):
    append_to_prompt: str
    model_id: str
    namespaces: NotRequired[list[str]]
    namespace_templates: NotRequired[list[str]]
    memory_record_schema: NotRequired[MemoryRecordSchemaDict]
