from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_retrieval_result_content_column import TypeRetrievalResultContentColumnOrStr


class RetrievalResultContentColumn(SdkBaseModel):
    column_name: Optional[str] = Field(default=UNSET, alias="columnName")
    """The name of the column."""

    column_value: Optional[str] = Field(default=UNSET, alias="columnValue")
    """The value in the column."""

    type_: Optional[TypeRetrievalResultContentColumnOrStr] = Field(default=UNSET, alias="type")
    """The data type of the value."""


class RetrievalResultContentColumnDict(TypedDict):
    column_name: NotRequired[str]
    column_value: NotRequired[str]
    type_: NotRequired[TypeRetrievalResultContentColumnOrStr]
