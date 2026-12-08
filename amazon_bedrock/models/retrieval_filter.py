from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_attribute import FilterAttribute, FilterAttributeDict


class RetrievalFilter(SdkBaseModel):
    """Exactly one member is set."""

    equals: Optional[FilterAttribute] = UNSET
    not_equals: Optional[FilterAttribute] = Field(default=UNSET, alias="notEquals")
    greater_than: Optional[FilterAttribute] = Field(default=UNSET, alias="greaterThan")
    greater_than_or_equals: Optional[FilterAttribute] = Field(default=UNSET, alias="greaterThanOrEquals")
    less_than: Optional[FilterAttribute] = Field(default=UNSET, alias="lessThan")
    less_than_or_equals: Optional[FilterAttribute] = Field(default=UNSET, alias="lessThanOrEquals")
    in_: Optional[FilterAttribute] = Field(default=UNSET, alias="in")
    not_in: Optional[FilterAttribute] = Field(default=UNSET, alias="notIn")
    starts_with: Optional[FilterAttribute] = Field(default=UNSET, alias="startsWith")
    list_contains: Optional[FilterAttribute] = Field(default=UNSET, alias="listContains")
    string_contains: Optional[FilterAttribute] = Field(default=UNSET, alias="stringContains")
    and_all: Optional[list[RetrievalFilter]] = Field(default=UNSET, alias="andAll")
    """Knowledge base data sources are returned if their metadata attributes fulfill all the filter conditions inside
    this list."""

    or_all: Optional[list[RetrievalFilter]] = Field(default=UNSET, alias="orAll")
    """Knowledge base data sources are returned if their metadata attributes fulfill at least one of the filter
    conditions inside this list."""


class RetrievalFilterDict(TypedDict):
    equals: NotRequired[FilterAttributeDict]
    not_equals: NotRequired[FilterAttributeDict]
    greater_than: NotRequired[FilterAttributeDict]
    greater_than_or_equals: NotRequired[FilterAttributeDict]
    less_than: NotRequired[FilterAttributeDict]
    less_than_or_equals: NotRequired[FilterAttributeDict]
    in_: NotRequired[FilterAttributeDict]
    not_in: NotRequired[FilterAttributeDict]
    starts_with: NotRequired[FilterAttributeDict]
    list_contains: NotRequired[FilterAttributeDict]
    string_contains: NotRequired[FilterAttributeDict]
    and_all: NotRequired[list[RetrievalFilterDict]]
    or_all: NotRequired[list[RetrievalFilterDict]]
