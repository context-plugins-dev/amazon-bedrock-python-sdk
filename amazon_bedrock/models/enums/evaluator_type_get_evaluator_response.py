from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluatorTypeGetEvaluatorResponse(str, Enum):
    """The kind of evaluator resource. Valid values: Builtin – An Amazon Web Services-managed global evaluator.
    ThirdParty – An Amazon Web Services-managed global evaluator from a third-party provider. Custom – A
    customer-created evaluator. CustomCode – A customer-created code-based evaluator. CustomDerived – A customer-created
    evaluator derived from an existing base evaluator."""

    BUILTIN = "Builtin"
    THIRD_PARTY = "ThirdParty"
    CUSTOM = "Custom"
    CUSTOM_CODE = "CustomCode"
    CUSTOM_DERIVED = "CustomDerived"

    __str__ = str.__str__


EvaluatorTypeGetEvaluatorResponseOrStr: TypeAlias = Annotated[
    EvaluatorTypeGetEvaluatorResponse | str, open_enum_validator(EvaluatorTypeGetEvaluatorResponse)
]
