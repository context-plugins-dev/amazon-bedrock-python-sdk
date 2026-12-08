from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MemoryJsonData(SdkBaseModel):
    content: dict[str, Any]
    """The JSON content of the payload. Accepts any JSON value, including objects, arrays, strings, numbers, booleans,
    and null. The maximum size is 100 KB."""


class MemoryJsonDataDict(TypedDict):
    content: dict[str, Any]
