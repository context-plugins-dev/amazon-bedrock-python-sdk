from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplicationType(str, Enum):
    """Specifies whether the evaluation job is for evaluating a model or evaluating a knowledge base (retrieval and
    response generation)."""

    MODEL_EVALUATION = "ModelEvaluation"
    RAG_EVALUATION = "RagEvaluation"

    __str__ = str.__str__


ApplicationTypeOrStr: TypeAlias = Annotated[ApplicationType | str, open_enum_validator(ApplicationType)]
