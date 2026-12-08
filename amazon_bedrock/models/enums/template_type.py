from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateType(str, Enum):
    """The type of prompt template."""

    TEXT = "TEXT"
    CHAT = "CHAT"

    __str__ = str.__str__


TemplateTypeOrStr: TypeAlias = Annotated[TemplateType | str, open_enum_validator(TemplateType)]
