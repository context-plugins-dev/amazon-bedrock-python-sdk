from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kms_key_source_type import KmsKeySourceType, KmsKeySourceTypeDict


class PrivateKeySource(SdkBaseModel):
    """Exactly one member is set."""

    kms_key_source: Optional[KmsKeySourceType] = Field(default=UNSET, alias="kmsKeySource")


class PrivateKeySourceDict(TypedDict):
    kms_key_source: NotRequired[KmsKeySourceTypeDict]
