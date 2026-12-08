from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateTypeAmazonBedrockPromptsApi(str, Enum):
    """The type of prompt template to use."""

    TEXT = "TEXT"
    CHAT = "CHAT"

    __str__ = str.__str__


TemplateTypeAmazonBedrockPromptsApiOrStr: TypeAlias = Annotated[
    TemplateTypeAmazonBedrockPromptsApi | str, open_enum_validator(TemplateTypeAmazonBedrockPromptsApi)
]
