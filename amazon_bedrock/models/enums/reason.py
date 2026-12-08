from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    CANNOT_PARSE = "CannotParse"
    FIELD_VALIDATION_FAILED = "FieldValidationFailed"
    IDEMPOTENT_PARAMETER_MISMATCH_EXCEPTION = "IdempotentParameterMismatchException"
    EVENT_IN_OTHER_SESSION = "EventInOtherSession"
    RESOURCE_CONFLICT = "ResourceConflict"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
