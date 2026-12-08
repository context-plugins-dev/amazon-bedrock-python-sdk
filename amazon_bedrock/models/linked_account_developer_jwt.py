from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LinkedAccountDeveloperJwt(SdkBaseModel):
    kid: str
    """The key ID (kid) from the JWT header. Identifies which key was used to sign the JWT."""

    sub: str
    """The subject (sub) claim from the JWT payload. Identifies the principal that is the subject of the JWT."""


class LinkedAccountDeveloperJwtDict(TypedDict):
    kid: str
    sub: str
