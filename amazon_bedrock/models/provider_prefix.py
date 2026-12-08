from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProviderPrefix(SdkBaseModel):
    strip: Optional[bool] = UNSET
    """Whether clients can omit the provider prefix from model IDs. If true, the gateway accepts model IDs without the
    prefix and restores the full prefixed form before forwarding to the provider. The default is false."""

    separator: Optional[str] = UNSET
    """The single character that separates the provider prefix from the model name (for example, .). The default is
    .."""


class ProviderPrefixDict(TypedDict):
    strip: NotRequired[bool]
    separator: NotRequired[str]
