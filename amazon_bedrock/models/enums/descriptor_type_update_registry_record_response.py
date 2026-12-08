from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DescriptorTypeUpdateRegistryRecordResponse(str, Enum):
    """The descriptor type of the updated registry record. Possible values are MCP, A2A, CUSTOM, and AGENT_SKILLS."""

    MCP = "MCP"
    A2_A = "A2A"
    CUSTOM = "CUSTOM"
    AGENT_SKILLS = "AGENT_SKILLS"

    __str__ = str.__str__


DescriptorTypeUpdateRegistryRecordResponseOrStr: TypeAlias = Annotated[
    DescriptorTypeUpdateRegistryRecordResponse | str, open_enum_validator(DescriptorTypeUpdateRegistryRecordResponse)
]
