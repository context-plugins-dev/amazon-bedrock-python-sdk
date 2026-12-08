from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .linked_account_developer_jwt import LinkedAccountDeveloperJwt, LinkedAccountDeveloperJwtDict
from .linked_account_email import LinkedAccountEmail, LinkedAccountEmailDict
from .linked_account_o_auth2 import LinkedAccountOAuth2, LinkedAccountOAuth2Dict
from .linked_account_sms import LinkedAccountSms, LinkedAccountSmsDict


class LinkedAccount(SdkBaseModel):
    """Exactly one member is set."""

    email: Optional[LinkedAccountEmail] = UNSET
    sms: Optional[LinkedAccountSms] = UNSET
    developer_jwt: Optional[LinkedAccountDeveloperJwt] = Field(default=UNSET, alias="developerJwt")
    o_auth2: Optional[LinkedAccountOAuth2] = Field(default=UNSET, alias="oAuth2")
    """Exactly one member is set."""


class LinkedAccountDict(TypedDict):
    email: NotRequired[LinkedAccountEmailDict]
    sms: NotRequired[LinkedAccountSmsDict]
    developer_jwt: NotRequired[LinkedAccountDeveloperJwtDict]
    o_auth2: NotRequired[LinkedAccountOAuth2Dict]
