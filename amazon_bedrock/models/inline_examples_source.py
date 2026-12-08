from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InlineExamplesSource(SdkBaseModel):
    examples: list[dict[str, Any]]
    """Examples to add. Each example is assigned an auto-generated UUID."""


class InlineExamplesSourceDict(TypedDict):
    examples: list[dict[str, Any]]
