from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamProcessingMode(str, Enum):
    """The processing mode. The processing mode. For more information, see Configure streaming response behavior in the
    Amazon Bedrock User Guide."""

    SYNC = "sync"
    ASYNC = "async"

    __str__ = str.__str__


StreamProcessingModeOrStr: TypeAlias = Annotated[StreamProcessingMode | str, open_enum_validator(StreamProcessingMode)]
