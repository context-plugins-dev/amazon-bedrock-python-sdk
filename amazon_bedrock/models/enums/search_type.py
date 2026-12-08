from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SearchType(str, Enum):
    """The search type for the Model Context Protocol gateway. This field specifies how the gateway handles search
    operations."""

    SEMANTIC = "SEMANTIC"

    __str__ = str.__str__


SearchTypeOrStr: TypeAlias = Annotated[SearchType | str, open_enum_validator(SearchType)]
