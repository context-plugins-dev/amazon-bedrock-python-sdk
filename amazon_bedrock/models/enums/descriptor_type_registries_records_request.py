from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DescriptorTypeRegistriesRecordsRequest(str, Enum):
    """The descriptor type of the registry record. MCP - Model Context Protocol descriptor for MCP-compatible servers
    and tools. A2A - Agent-to-Agent protocol descriptor. CUSTOM - Custom descriptor type for resources such as APIs,
    Lambda functions, or servers not conforming to a standard protocol. AGENT_SKILLS - Agent skills descriptor for
    defining agent skill definitions."""

    MCP = "MCP"
    A2_A = "A2A"
    CUSTOM = "CUSTOM"
    AGENT_SKILLS = "AGENT_SKILLS"

    __str__ = str.__str__


DescriptorTypeRegistriesRecordsRequestOrStr: TypeAlias = Annotated[
    DescriptorTypeRegistriesRecordsRequest | str, open_enum_validator(DescriptorTypeRegistriesRecordsRequest)
]
