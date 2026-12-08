from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Step(str, Enum):
    """The current step in the retrieval process."""

    PLANNING = "Planning"
    RETRIEVAL = "Retrieval"
    SPECULATIVE_RETRIEVAL = "SpeculativeRetrieval"
    FULL_DOCUMENT_EXPANSION = "FullDocumentExpansion"
    SESSION_HISTORY_LOAD = "SessionHistoryLoad"
    CODE_EXECUTION = "CodeExecution"

    __str__ = str.__str__


StepOrStr: TypeAlias = Annotated[Step | str, open_enum_validator(Step)]
