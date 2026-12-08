from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DescriptorTypeRegistriesRecordsRequestUpdateRegistryRecord(str, Enum):
    """The updated descriptor type for the registry record. Changing the descriptor type may require updating the
    descriptors field to match the new type's schema requirements."""

    MCP = "MCP"
    A2_A = "A2A"
    CUSTOM = "CUSTOM"
    AGENT_SKILLS = "AGENT_SKILLS"

    __str__ = str.__str__


DescriptorTypeRegistriesRecordsRequestUpdateRegistryRecordOrStr: TypeAlias = Annotated[
    DescriptorTypeRegistriesRecordsRequestUpdateRegistryRecord | str,
    open_enum_validator(DescriptorTypeRegistriesRecordsRequestUpdateRegistryRecord),
]
