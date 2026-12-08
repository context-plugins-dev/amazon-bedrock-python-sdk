from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectionMode(str, Enum):
    """Specifies whether to consider all metadata when reranking, or only the metadata that you select. If you specify
    SELECTIVE, include the selectiveModeConfiguration field."""

    SELECTIVE = "SELECTIVE"
    ALL = "ALL"

    __str__ = str.__str__


SelectionModeOrStr: TypeAlias = Annotated[SelectionMode | str, open_enum_validator(SelectionMode)]
