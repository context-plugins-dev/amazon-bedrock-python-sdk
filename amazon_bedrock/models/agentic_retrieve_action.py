from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_action_details import AgenticRetrieveActionDetails, AgenticRetrieveActionDetailsDict
from .agentic_retrieve_code_execution_details import (
    AgenticRetrieveCodeExecutionDetails,
    AgenticRetrieveCodeExecutionDetailsDict,
)
from .agentic_retrieve_full_doc_expansion_details import (
    AgenticRetrieveFullDocExpansionDetails,
    AgenticRetrieveFullDocExpansionDetailsDict,
)
from .agentic_retrieve_memory_retrieve_details import (
    AgenticRetrieveMemoryRetrieveDetails,
    AgenticRetrieveMemoryRetrieveDetailsDict,
)


class AgenticRetrieveAction(SdkBaseModel):
    retrieve: Optional[AgenticRetrieveActionDetails] = UNSET
    full_document_expansion: Optional[AgenticRetrieveFullDocExpansionDetails] = Field(
        default=UNSET, alias="fullDocumentExpansion"
    )
    memory_retrieve: Optional[AgenticRetrieveMemoryRetrieveDetails] = Field(default=UNSET, alias="memoryRetrieve")
    code_execution: Optional[AgenticRetrieveCodeExecutionDetails] = Field(default=UNSET, alias="codeExecution")


class AgenticRetrieveActionDict(TypedDict):
    retrieve: NotRequired[AgenticRetrieveActionDetailsDict]
    full_document_expansion: NotRequired[AgenticRetrieveFullDocExpansionDetailsDict]
    memory_retrieve: NotRequired[AgenticRetrieveMemoryRetrieveDetailsDict]
    code_execution: NotRequired[AgenticRetrieveCodeExecutionDetailsDict]
