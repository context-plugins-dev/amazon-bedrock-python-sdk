from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Provider(str, Enum):
    """The source of the evaluator's logic: Amazon Web Services, a third-party library, or you."""

    AWS = "AWS"
    DEEP_EVAL = "DeepEval"
    AUTO_EVAL = "AutoEval"
    CUSTOM = "Custom"

    __str__ = str.__str__


ProviderOrStr: TypeAlias = Annotated[Provider | str, open_enum_validator(Provider)]
