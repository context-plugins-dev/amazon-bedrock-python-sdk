from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BadGatewayExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The name of the dependency that caused the issue, such as Amazon Bedrock, Lambda, or STS."""


class BadGatewayExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_name: NotRequired[str]
