from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputTags(str, Enum):
    """Whether to honor or ignore input tags at runtime."""

    HONOR = "HONOR"
    IGNORE = "IGNORE"

    __str__ = str.__str__


InputTagsOrStr: TypeAlias = Annotated[InputTags | str, open_enum_validator(InputTags)]
