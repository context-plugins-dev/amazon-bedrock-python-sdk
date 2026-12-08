from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_amazon_bedrock_rules_api import ErrorAmazonBedrockRulesApiOrStr


class FallbackTriggers(SdkBaseModel):
    status_codes: Optional[list[str]] = Field(default=UNSET, alias="statusCodes")
    """The HTTP status codes returned by the target that trigger a fallback. You can specify the following: An exact
    status code – A three-digit code, such as 429. A class of status codes – The first digit followed by XX, such as
    5XX, which matches every code from 500 to 599. Only 4XX and 5XX codes are supported. Throttling by the gateway
    itself doesn't trigger a fallback."""

    errors: Optional[list[ErrorAmazonBedrockRulesApiOrStr]] = UNSET
    """The errors that trigger a fallback. You can specify the following: CONNECTION_ERROR – The gateway couldn't
    connect to the target because the connection was refused, reset, or timed out. The request didn't reach the target.
    FIRST_BYTE_TIMEOUT – The target accepted the connection but didn't return the first byte of the response within
    firstByteTimeoutMilliseconds. The gateway abandons the request before any of the response reaches you. UNROUTABLE –
    The gateway couldn't route the request to the target, for example because the target doesn't exist or doesn't
    support the request path. These errors"""


class FallbackTriggersDict(TypedDict):
    status_codes: NotRequired[list[str]]
    errors: NotRequired[list[ErrorAmazonBedrockRulesApiOrStr]]
