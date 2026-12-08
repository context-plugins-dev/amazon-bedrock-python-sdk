from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentFieldForReranking(SdkBaseModel):
    field_name: str = Field(alias="fieldName")
    """The name of the metadata field to include or exclude during reranking."""


class BedrockAgentFieldForRerankingDict(TypedDict):
    field_name: str
