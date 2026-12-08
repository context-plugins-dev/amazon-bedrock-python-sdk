from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserContext(SdkBaseModel):
    user_id: str = Field(alias="userId")
    """The identifier of the user making the retrieval request."""


class UserContextDict(TypedDict):
    user_id: str
