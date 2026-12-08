from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credential_rotation_config import CredentialRotationConfig, CredentialRotationConfigDict


class PaymentsManagersConnectorsRotateCredentialsRequest(SdkBaseModel):
    credentials_to_rotate: CredentialRotationConfig = Field(alias="credentialsToRotate")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""


class PaymentsManagersConnectorsRotateCredentialsRequestDict(TypedDict):
    credentials_to_rotate: CredentialRotationConfigDict
    client_token: NotRequired[str]
