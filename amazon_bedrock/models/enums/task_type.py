from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskType(str, Enum):
    """The the type of task you want to evaluate for your evaluation job. This applies only to model evaluation jobs and
    is ignored for knowledge base evaluation jobs."""

    SUMMARIZATION = "Summarization"
    CLASSIFICATION = "Classification"
    QUESTION_AND_ANSWER = "QuestionAndAnswer"
    GENERATION = "Generation"
    CUSTOM = "Custom"

    __str__ = str.__str__


TaskTypeOrStr: TypeAlias = Annotated[TaskType | str, open_enum_validator(TaskType)]
