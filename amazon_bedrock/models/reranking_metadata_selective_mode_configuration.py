from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_for_reranking import FieldForReranking, FieldForRerankingDict


class RerankingMetadataSelectiveModeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    fields_to_include: Optional[list[FieldForReranking]] = Field(default=UNSET, alias="fieldsToInclude")
    """A list of metadata field names to explicitly include in the reranking process. Only these fields will be
    considered when reordering search results. This parameter cannot be used together with fieldsToExclude."""

    fields_to_exclude: Optional[list[FieldForReranking]] = Field(default=UNSET, alias="fieldsToExclude")
    """A list of metadata field names to explicitly exclude from the reranking process. All metadata fields except these
    will be considered when reordering search results. This parameter cannot be used together with fieldsToInclude."""


class RerankingMetadataSelectiveModeConfigurationDict(TypedDict):
    fields_to_include: NotRequired[list[FieldForRerankingDict]]
    fields_to_exclude: NotRequired[list[FieldForRerankingDict]]
