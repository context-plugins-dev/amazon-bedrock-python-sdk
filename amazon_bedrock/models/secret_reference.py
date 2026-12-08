from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecretReference(SdkBaseModel):
    secret_id: str = Field(alias="secretId")
    """The ID of the Amazon Web Services Secrets Manager secret that stores the secret value."""

    json_key: str = Field(alias="jsonKey")
    """The JSON key used to extract the secret value from the Amazon Web Services Secrets Manager secret."""


class SecretReferenceDict(TypedDict):
    secret_id: str
    json_key: str
