from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultSalesforceLocation(SdkBaseModel):
    url: Optional[str] = UNSET
    """The Salesforce host URL for the data source location."""


class RetrievalResultSalesforceLocationDict(TypedDict):
    url: NotRequired[str]
