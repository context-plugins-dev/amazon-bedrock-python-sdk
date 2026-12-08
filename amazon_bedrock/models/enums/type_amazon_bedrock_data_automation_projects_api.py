from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockDataAutomationProjectsApi(str, Enum):
    AUDIO_CONTENT_MODERATION = "AUDIO_CONTENT_MODERATION"
    TRANSCRIPT = "TRANSCRIPT"
    TOPIC_CONTENT_MODERATION = "TOPIC_CONTENT_MODERATION"

    __str__ = str.__str__


TypeAmazonBedrockDataAutomationProjectsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockDataAutomationProjectsApi | str, open_enum_validator(TypeAmazonBedrockDataAutomationProjectsApi)
]
