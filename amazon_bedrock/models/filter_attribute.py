from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FilterAttribute(SdkBaseModel):
    key: str
    """The name of metadata attribute/field, which must match the name in your data source/document metadata."""

    value: dict[str, Any]
    """The value of the metadata attribute/field."""


class FilterAttributeDict(TypedDict):
    key: str
    value: dict[str, Any]
