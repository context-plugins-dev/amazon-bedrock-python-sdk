from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OnBehalfOfAuthenticationConfig(SdkBaseModel):
    client_authentication_method: Literal["NO_CLIENT"] = Field(default="NO_CLIENT", alias="clientAuthenticationMethod")
    """The client authentication method to use during the on-behalf-of token exchange. The NO_CLIENT option omits the
    clientId and clientSecret during the on-behalf-of token exchange with the identity provider."""


class OnBehalfOfAuthenticationConfigDict(TypedDict):
    client_authentication_method: Literal["NO_CLIENT"]
