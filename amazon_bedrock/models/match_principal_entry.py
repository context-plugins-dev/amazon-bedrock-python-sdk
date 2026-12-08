from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_principal import IamPrincipal, IamPrincipalDict


class MatchPrincipalEntry(SdkBaseModel):
    """Exactly one member is set."""

    iam_principal: Optional[IamPrincipal] = Field(default=UNSET, alias="iamPrincipal")


class MatchPrincipalEntryDict(TypedDict):
    iam_principal: NotRequired[IamPrincipalDict]
