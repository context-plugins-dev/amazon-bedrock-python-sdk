from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.attribute import AttributeOrStr
from .enums.order import OrderOrStr


class IngestionJobSortBy(SdkBaseModel):
    attribute: AttributeOrStr
    """The name of field or attribute to apply sorting of data."""

    order: OrderOrStr
    """The order for sorting the data."""


class IngestionJobSortByDict(TypedDict):
    attribute: AttributeOrStr
    order: OrderOrStr
