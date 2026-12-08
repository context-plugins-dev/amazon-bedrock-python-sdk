from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_mcp_descriptor_fields import UpdatedMcpDescriptorFields, UpdatedMcpDescriptorFieldsDict


class UpdatedMcpDescriptor(SdkBaseModel):
    optional_value: Optional[UpdatedMcpDescriptorFields] = Field(default=UNSET, alias="optionalValue")


class UpdatedMcpDescriptorDict(TypedDict):
    optional_value: NotRequired[UpdatedMcpDescriptorFieldsDict]
