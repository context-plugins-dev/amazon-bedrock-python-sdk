from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scope import ScopeOrStr
from .web_crawler_limits import WebCrawlerLimits, WebCrawlerLimitsDict


class WebCrawlerConfiguration(SdkBaseModel):
    crawler_limits: Optional[WebCrawlerLimits] = Field(default=UNSET, alias="crawlerLimits")
    inclusion_filters: Optional[list[str]] = Field(default=UNSET, alias="inclusionFilters")
    """A list of one or more inclusion regular expression patterns to include certain URLs. If you specify an inclusion
    and exclusion filter/pattern and both match a URL, the exclusion filter takes precedence and the web content of the
    URL isn’t crawled."""

    exclusion_filters: Optional[list[str]] = Field(default=UNSET, alias="exclusionFilters")
    """A list of one or more exclusion regular expression patterns to exclude certain URLs. If you specify an inclusion
    and exclusion filter/pattern and both match a URL, the exclusion filter takes precedence and the web content of the
    URL isn’t crawled."""

    scope: Optional[ScopeOrStr] = UNSET
    """The scope of what is crawled for your URLs. You can choose to crawl only web pages that belong to the same host
    or primary domain. For example, only web pages that contain the seed URL
    "https://docs.aws.amazon.com/bedrock/latest/userguide/" and no other domains. You can choose to include sub domains
    in addition to the host or primary domain. For example, web pages that contain "aws.amazon.com" can also include sub
    domain "docs.aws.amazon.com"."""

    user_agent: Optional[str] = Field(default=UNSET, alias="userAgent")
    """Returns the user agent suffix for your web crawler."""

    user_agent_header: Optional[str] = Field(default=UNSET, alias="userAgentHeader")
    """A string used for identifying the crawler or bot when it accesses a web server. The user agent header value
    consists of the bedrockbot, UUID, and a user agent suffix for your crawler (if one is provided). By default, it is
    set to bedrockbot_UUID. You can optionally append a custom suffix to bedrockbot_UUID to allowlist a specific user
    agent permitted to access your source URLs."""


class WebCrawlerConfigurationDict(TypedDict):
    crawler_limits: NotRequired[WebCrawlerLimitsDict]
    inclusion_filters: NotRequired[list[str]]
    exclusion_filters: NotRequired[list[str]]
    scope: NotRequired[ScopeOrStr]
    user_agent: NotRequired[str]
    user_agent_header: NotRequired[str]
