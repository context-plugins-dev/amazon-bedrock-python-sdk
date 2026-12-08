from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PromptRouterTrace(SdkBaseModel):
    invoked_model_id: Optional[str] = Field(default=UNSET, alias="invokedModelId")
    """The ID of the invoked model."""


class PromptRouterTraceDict(TypedDict):
    invoked_model_id: NotRequired[str]
