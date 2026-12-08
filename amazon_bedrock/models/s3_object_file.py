from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3ObjectFile(SdkBaseModel):
    uri: str
    """The uri of the s3 object."""


class S3ObjectFileDict(TypedDict):
    uri: str
