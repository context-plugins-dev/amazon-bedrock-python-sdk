from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agentic_retrieve_message_content import AgenticRetrieveMessageContent, AgenticRetrieveMessageContentDict
from .agentic_retrieve_source_retriever import AgenticRetrieveSourceRetriever, AgenticRetrieveSourceRetrieverDict


class AgenticRetrieveActionDetails(SdkBaseModel):
    input_query: AgenticRetrieveMessageContent = Field(alias="inputQuery")
    source_retrievers: list[AgenticRetrieveSourceRetriever] = Field(alias="sourceRetrievers")
    """The list of source retrievers targeted by this action."""


class AgenticRetrieveActionDetailsDict(TypedDict):
    input_query: AgenticRetrieveMessageContentDict
    source_retrievers: list[AgenticRetrieveSourceRetrieverDict]
