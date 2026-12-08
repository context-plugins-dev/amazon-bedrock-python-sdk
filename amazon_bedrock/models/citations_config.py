from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CitationsConfig(SdkBaseModel):
    enabled: bool
    """Specifies whether citations from the selected document should be used in the model's response. When set to true,
    the model can generate citations that reference the source documents used to inform the response."""


class CitationsConfigDict(TypedDict):
    enabled: bool
