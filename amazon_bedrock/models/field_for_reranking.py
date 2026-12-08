from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FieldForReranking(SdkBaseModel):
    field_name: str = Field(alias="fieldName")
    """The name of the metadata field to be used during the reranking process."""


class FieldForRerankingDict(TypedDict):
    field_name: str
