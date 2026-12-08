from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserIdentifier(SdkBaseModel):
    """Exactly one member is set."""

    user_token: Optional[str] = Field(default=UNSET, alias="userToken")
    """The OAuth2.0 token issued by the user’s identity provider that was used to generate the workload access token"""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The ID of the user for whom you have retrieved a workload access token for"""


class UserIdentifierDict(TypedDict):
    user_token: NotRequired[str]
    user_id: NotRequired[str]
