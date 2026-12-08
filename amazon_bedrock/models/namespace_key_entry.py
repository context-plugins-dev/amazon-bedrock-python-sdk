from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .namespace_key_validation import NamespaceKeyValidation, NamespaceKeyValidationDict


class NamespaceKeyEntry(SdkBaseModel):
    key: str
    """The namespace variable key name."""

    validation: Optional[NamespaceKeyValidation] = UNSET


class NamespaceKeyEntryDict(TypedDict):
    key: str
    validation: NotRequired[NamespaceKeyValidationDict]
