from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplicationTypeEquals(str, Enum):
    MODEL_EVALUATION = "ModelEvaluation"
    RAG_EVALUATION = "RagEvaluation"

    __str__ = str.__str__


ApplicationTypeEqualsOrStr: TypeAlias = Annotated[
    ApplicationTypeEquals | str, open_enum_validator(ApplicationTypeEquals)
]
