from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelInvocationType(str, Enum):
    """The invocation endpoint for ModelInvocationJob"""

    INVOKE_MODEL = "InvokeModel"
    CONVERSE = "Converse"

    __str__ = str.__str__


ModelInvocationTypeOrStr: TypeAlias = Annotated[ModelInvocationType | str, open_enum_validator(ModelInvocationType)]
