from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvocationLogSource(SdkBaseModel):
    """Exactly one member is set."""

    s3_uri: Optional[str] = Field(default=UNSET, alias="s3Uri")
    """The URI of an invocation log in a bucket."""


class InvocationLogSourceDict(TypedDict):
    s3_uri: NotRequired[str]
