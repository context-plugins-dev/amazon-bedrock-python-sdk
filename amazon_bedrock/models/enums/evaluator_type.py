from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluatorType(str, Enum):
    """The type of evaluator, indicating whether it is a built-in evaluator provided by the service or a custom
    evaluator created by the user."""

    BUILTIN = "Builtin"
    THIRD_PARTY = "ThirdParty"
    CUSTOM = "Custom"
    CUSTOM_CODE = "CustomCode"
    CUSTOM_DERIVED = "CustomDerived"

    __str__ = str.__str__


EvaluatorTypeOrStr: TypeAlias = Annotated[EvaluatorType | str, open_enum_validator(EvaluatorType)]
