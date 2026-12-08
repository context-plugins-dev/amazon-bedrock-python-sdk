from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePromptRouterResponse(SdkBaseModel):
    prompt_router_arn: Optional[str] = Field(default=UNSET, alias="promptRouterArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the prompt router."""


class CreatePromptRouterResponseDict(TypedDict):
    prompt_router_arn: NotRequired[str]
