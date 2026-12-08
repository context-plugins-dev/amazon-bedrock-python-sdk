from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LegalTerm(SdkBaseModel):
    url: Optional[str] = UNSET
    """URL to the legal term document."""


class LegalTermDict(TypedDict):
    url: NotRequired[str]
