from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StrategyHarnessManagedMemoryConfiguration(str, Enum):
    SEMANTIC = "SEMANTIC"
    SUMMARIZATION = "SUMMARIZATION"
    USER_PREFERENCE = "USER_PREFERENCE"
    EPISODIC = "EPISODIC"

    __str__ = str.__str__


StrategyHarnessManagedMemoryConfigurationOrStr: TypeAlias = Annotated[
    StrategyHarnessManagedMemoryConfiguration | str, open_enum_validator(StrategyHarnessManagedMemoryConfiguration)
]
