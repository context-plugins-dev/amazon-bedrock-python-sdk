from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    description: Optional[str] = UNSET
    """A description of the data ingestion job."""


class KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict(TypedDict):
    client_token: NotRequired[str]
    description: NotRequired[str]
