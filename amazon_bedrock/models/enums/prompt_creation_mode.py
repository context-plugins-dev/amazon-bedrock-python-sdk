from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PromptCreationMode(str, Enum):
    """Specifies whether to override the default prompt template for this promptType. Set this value to OVERRIDDEN to
    use the prompt that you provide in the basePromptTemplate. If you leave it as DEFAULT, the agent uses a default
    prompt template."""

    DEFAULT = "DEFAULT"
    OVERRIDDEN = "OVERRIDDEN"

    __str__ = str.__str__


PromptCreationModeOrStr: TypeAlias = Annotated[PromptCreationMode | str, open_enum_validator(PromptCreationMode)]
