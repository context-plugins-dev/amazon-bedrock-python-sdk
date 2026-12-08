from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DescriptorType(str, Enum):
    """The type of descriptor associated with this registry record."""

    MCP = "MCP"
    A2_A = "A2A"
    CUSTOM = "CUSTOM"
    AGENT_SKILLS = "AGENT_SKILLS"

    __str__ = str.__str__


DescriptorTypeOrStr: TypeAlias = Annotated[DescriptorType | str, open_enum_validator(DescriptorType)]
