from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_type import DataSourceType, DataSourceTypeDict


class DatasetsExamplesAddRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    source: DataSourceType
    """Exactly one member is set."""


class DatasetsExamplesAddRequestDict(TypedDict):
    client_token: NotRequired[str]
    source: DataSourceTypeDict
