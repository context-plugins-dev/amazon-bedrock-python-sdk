from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DescriptorTypeListRegistryRecords(str, Enum):
    MCP = "MCP"
    A2_A = "A2A"
    CUSTOM = "CUSTOM"
    AGENT_SKILLS = "AGENT_SKILLS"

    __str__ = str.__str__


DescriptorTypeListRegistryRecordsOrStr: TypeAlias = Annotated[
    DescriptorTypeListRegistryRecords | str, open_enum_validator(DescriptorTypeListRegistryRecords)
]
