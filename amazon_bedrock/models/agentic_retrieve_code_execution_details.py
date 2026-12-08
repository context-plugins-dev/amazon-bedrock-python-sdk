from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_code_execution_document import (
    AgenticRetrieveCodeExecutionDocument,
    AgenticRetrieveCodeExecutionDocumentDict,
)


class AgenticRetrieveCodeExecutionDetails(SdkBaseModel):
    documents: Optional[list[AgenticRetrieveCodeExecutionDocument]] = UNSET
    """The documents that the code reads. This field is present when the code reads documents."""


class AgenticRetrieveCodeExecutionDetailsDict(TypedDict):
    documents: NotRequired[list[AgenticRetrieveCodeExecutionDocumentDict]]
