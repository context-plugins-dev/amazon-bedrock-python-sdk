from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListPromptRouters(str, Enum):
    CUSTOM = "custom"
    DEFAULT = "default"

    __str__ = str.__str__


TypeListPromptRoutersOrStr: TypeAlias = Annotated[
    TypeListPromptRouters | str, open_enum_validator(TypeListPromptRouters)
]
