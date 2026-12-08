from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata import Metadata, MetadataDict
from .retrieved_reference import RetrievedReference, RetrievedReferenceDict


class KnowledgeBaseLookupOutput(SdkBaseModel):
    retrieved_references: Optional[list[RetrievedReference]] = Field(default=UNSET, alias="retrievedReferences")
    """Contains metadata about the sources cited for the generated response."""

    metadata: Optional[Metadata] = UNSET


class KnowledgeBaseLookupOutputDict(TypedDict):
    retrieved_references: NotRequired[list[RetrievedReferenceDict]]
    metadata: NotRequired[MetadataDict]
