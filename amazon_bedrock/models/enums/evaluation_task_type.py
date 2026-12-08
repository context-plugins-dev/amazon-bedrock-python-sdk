from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationTaskType(str, Enum):
    SUMMARIZATION = "Summarization"
    CLASSIFICATION = "Classification"
    QUESTION_AND_ANSWER = "QuestionAndAnswer"
    GENERATION = "Generation"
    CUSTOM = "Custom"

    __str__ = str.__str__


EvaluationTaskTypeOrStr: TypeAlias = Annotated[EvaluationTaskType | str, open_enum_validator(EvaluationTaskType)]
