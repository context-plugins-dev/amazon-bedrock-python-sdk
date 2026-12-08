from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IngestionJobFilter(SdkBaseModel):
    attribute: Literal["STATUS"] = "STATUS"
    """The name of field or attribute to apply the filter."""

    operator: Literal["EQ"] = "EQ"
    """The operation to apply to the field or attribute."""

    values: list[str]
    """A list of values that belong to the field or attribute."""


class IngestionJobFilterDict(TypedDict):
    attribute: Literal["STATUS"]
    operator: Literal["EQ"]
    values: list[str]
