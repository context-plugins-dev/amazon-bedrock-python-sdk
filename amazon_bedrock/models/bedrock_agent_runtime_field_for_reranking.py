from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentRuntimeFieldForReranking(SdkBaseModel):
    field_name: str = Field(alias="fieldName")
    """The name of a metadata field to include in or exclude from consideration when reranking."""


class BedrockAgentRuntimeFieldForRerankingDict(TypedDict):
    field_name: str
