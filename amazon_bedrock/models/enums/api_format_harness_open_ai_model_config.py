from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiFormatHarnessOpenAiModelConfig(str, Enum):
    """The API format to use when calling the OpenAI provider."""

    CHAT_COMPLETIONS = "chat_completions"
    RESPONSES = "responses"

    __str__ = str.__str__


ApiFormatHarnessOpenAiModelConfigOrStr: TypeAlias = Annotated[
    ApiFormatHarnessOpenAiModelConfig | str, open_enum_validator(ApiFormatHarnessOpenAiModelConfig)
]
