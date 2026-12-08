from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .certificate_location import CertificateLocation, CertificateLocationDict


class Certificate(SdkBaseModel):
    location: CertificateLocation
    """Exactly one member is set."""


class CertificateDict(TypedDict):
    location: CertificateLocationDict
