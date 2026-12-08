from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatingSystem(str, Enum):
    """The operating system and CPU architecture for the instances."""

    LINUX_X86_64 = "LINUX_X86_64"
    LINUX_ARM64 = "LINUX_ARM64"

    __str__ = str.__str__


OperatingSystemOrStr: TypeAlias = Annotated[OperatingSystem | str, open_enum_validator(OperatingSystem)]
