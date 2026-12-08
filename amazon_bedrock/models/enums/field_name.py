from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FieldName(str, Enum):
    """The instruction field this entry is about. Present on review rejections of a specific field; absent when the
    failure applies to the whole review, because a client-side execution failure or a service fault has no single
    field."""

    RETRIEVAL_GUIDANCE = "RETRIEVAL_GUIDANCE"
    PERSONA = "PERSONA"
    ANSWER_FORMAT = "ANSWER_FORMAT"
    ANSWER_POLICY = "ANSWER_POLICY"

    __str__ = str.__str__


FieldNameOrStr: TypeAlias = Annotated[FieldName | str, open_enum_validator(FieldName)]
