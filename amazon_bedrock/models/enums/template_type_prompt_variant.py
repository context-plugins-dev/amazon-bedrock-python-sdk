from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateTypePromptVariant(str, Enum):
    """The type of prompt template to use."""

    TEXT = "TEXT"
    CHAT = "CHAT"

    __str__ = str.__str__


TemplateTypePromptVariantOrStr: TypeAlias = Annotated[
    TemplateTypePromptVariant | str, open_enum_validator(TemplateTypePromptVariant)
]
