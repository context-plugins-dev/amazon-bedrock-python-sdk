from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_action import AgenticRetrieveAction, AgenticRetrieveActionDict
from .agentic_retrieve_applied_instruction import (
    AgenticRetrieveAppliedInstruction,
    AgenticRetrieveAppliedInstructionDict,
)
from .agentic_retrieve_failure import AgenticRetrieveFailure, AgenticRetrieveFailureDict
from .agentic_retrieve_source_metadata import AgenticRetrieveSourceMetadata, AgenticRetrieveSourceMetadataDict
from .agentic_retrieve_trace_result_item import AgenticRetrieveTraceResultItem, AgenticRetrieveTraceResultItemDict
from .agentic_retrieve_warning import AgenticRetrieveWarning, AgenticRetrieveWarningDict
from .enums.status_agentic_retrieve_trace_event_attributes import StatusAgenticRetrieveTraceEventAttributesOrStr
from .enums.step import StepOrStr


class AgenticRetrieveTraceEventAttributes(SdkBaseModel):
    step: StepOrStr
    """The current step in the retrieval process."""

    status: StatusAgenticRetrieveTraceEventAttributesOrStr
    """The status of the current step."""

    message: str
    """A human-readable message describing the trace event."""

    actions: Optional[list[AgenticRetrieveAction]] = UNSET
    """The list of actions taken during this step."""

    warnings: Optional[list[AgenticRetrieveWarning]] = UNSET
    """Warnings generated during this step."""

    failures: Optional[list[AgenticRetrieveFailure]] = UNSET
    """Failures that occurred during this step."""

    retrieval_metadata: Optional[list[AgenticRetrieveSourceMetadata]] = Field(default=UNSET, alias="retrievalMetadata")
    """Metadata about the retrieval sources used."""

    retrieval_response: Optional[list[AgenticRetrieveTraceResultItem]] = Field(default=UNSET, alias="retrievalResponse")
    """The retrieval results from this step."""

    applied_instruction: Optional[AgenticRetrieveAppliedInstruction] = Field(default=UNSET, alias="appliedInstruction")


class AgenticRetrieveTraceEventAttributesDict(TypedDict):
    step: StepOrStr
    status: StatusAgenticRetrieveTraceEventAttributesOrStr
    message: str
    actions: NotRequired[list[AgenticRetrieveActionDict]]
    warnings: NotRequired[list[AgenticRetrieveWarningDict]]
    failures: NotRequired[list[AgenticRetrieveFailureDict]]
    retrieval_metadata: NotRequired[list[AgenticRetrieveSourceMetadataDict]]
    retrieval_response: NotRequired[list[AgenticRetrieveTraceResultItemDict]]
    applied_instruction: NotRequired[AgenticRetrieveAppliedInstructionDict]
