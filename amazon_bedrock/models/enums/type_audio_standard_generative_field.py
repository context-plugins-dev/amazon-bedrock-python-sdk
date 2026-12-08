from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAudioStandardGenerativeField(str, Enum):
    AUDIO_SUMMARY = "AUDIO_SUMMARY"
    IAB = "IAB"
    TOPIC_SUMMARY = "TOPIC_SUMMARY"

    __str__ = str.__str__


TypeAudioStandardGenerativeFieldOrStr: TypeAlias = Annotated[
    TypeAudioStandardGenerativeField | str, open_enum_validator(TypeAudioStandardGenerativeField)
]
