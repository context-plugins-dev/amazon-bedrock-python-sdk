from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reranking_model_type import RerankingModelTypeOrStr
from .managed_search_reranking_configuration import (
    ManagedSearchRerankingConfiguration,
    ManagedSearchRerankingConfigurationDict,
)
from .retrieval_filter import RetrievalFilter, RetrievalFilterDict


class ManagedSearchConfiguration(SdkBaseModel):
    number_of_results: Optional[int] = Field(default=UNSET, alias="numberOfResults")
    """The number of results to retrieve."""

    filter: Optional[RetrievalFilter] = UNSET
    """Exactly one member is set."""

    reranking_model_type: Optional[RerankingModelTypeOrStr] = Field(default=UNSET, alias="rerankingModelType")
    """The type of reranking model to use when reranking results retrieved from the managed search. Use CUSTOM to
    specify a model, MANAGED to use the service default, or NONE to disable reranking."""

    reranking_configuration: Optional[ManagedSearchRerankingConfiguration] = Field(
        default=UNSET, alias="rerankingConfiguration"
    )


class ManagedSearchConfigurationDict(TypedDict):
    number_of_results: NotRequired[int]
    filter: NotRequired[RetrievalFilterDict]
    reranking_model_type: NotRequired[RerankingModelTypeOrStr]
    reranking_configuration: NotRequired[ManagedSearchRerankingConfigurationDict]
