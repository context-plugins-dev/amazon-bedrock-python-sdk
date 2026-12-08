from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiFormat(str, Enum):
    """The API format to use when calling the Bedrock provider."""

    CONVERSE_STREAM = "converse_stream"
    RESPONSES = "responses"
    CHAT_COMPLETIONS = "chat_completions"

    __str__ = str.__str__


ApiFormatOrStr: TypeAlias = Annotated[ApiFormat | str, open_enum_validator(ApiFormat)]
