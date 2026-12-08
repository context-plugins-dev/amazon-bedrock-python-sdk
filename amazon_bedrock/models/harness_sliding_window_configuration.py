from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessSlidingWindowConfiguration(SdkBaseModel):
    messages_count: Optional[int] = Field(default=UNSET, alias="messagesCount")
    """The number of recent messages to retain in the context window."""


class HarnessSlidingWindowConfigurationDict(TypedDict):
    messages_count: NotRequired[int]
