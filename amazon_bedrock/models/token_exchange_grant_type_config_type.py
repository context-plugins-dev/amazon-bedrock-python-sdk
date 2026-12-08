from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.actor_token_content import ActorTokenContentOrStr


class TokenExchangeGrantTypeConfigType(SdkBaseModel):
    actor_token_content: ActorTokenContentOrStr = Field(alias="actorTokenContent")
    """The content type for the actor token in the token exchange."""

    actor_token_scopes: Optional[list[str]] = Field(default=UNSET, alias="actorTokenScopes")
    """The scopes for the actor token. Only valid when actorTokenContent is M2M."""


class TokenExchangeGrantTypeConfigTypeDict(TypedDict):
    actor_token_content: ActorTokenContentOrStr
    actor_token_scopes: NotRequired[list[str]]
