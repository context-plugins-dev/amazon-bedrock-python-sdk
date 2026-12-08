from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rerank_query import RerankQuery, RerankQueryDict
from .rerank_source import RerankSource, RerankSourceDict
from .reranking_configuration import RerankingConfiguration, RerankingConfigurationDict


class RerankRequest(SdkBaseModel):
    queries: list[RerankQuery]
    """An array of objects, each of which contains information about a query to submit to the reranker model."""

    sources: list[RerankSource]
    """An array of objects, each of which contains information about the sources to rerank."""

    reranking_configuration: RerankingConfiguration = Field(alias="rerankingConfiguration")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results was greater than could fit in a response, a token is returned in the nextToken
    field. You can enter that token in this field to return the next batch of results."""


class RerankRequestDict(TypedDict):
    queries: list[RerankQueryDict]
    sources: list[RerankSourceDict]
    reranking_configuration: RerankingConfigurationDict
    next_token: NotRequired[str]
