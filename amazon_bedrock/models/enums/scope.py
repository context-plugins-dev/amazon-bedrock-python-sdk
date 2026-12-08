from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scope(str, Enum):
    """The scope of what is crawled for your URLs. You can choose to crawl only web pages that belong to the same host
    or primary domain. For example, only web pages that contain the seed URL
    "https://docs.aws.amazon.com/bedrock/latest/userguide/" and no other domains. You can choose to include sub domains
    in addition to the host or primary domain. For example, web pages that contain "aws.amazon.com" can also include sub
    domain "docs.aws.amazon.com"."""

    HOST_ONLY = "HOST_ONLY"
    SUBDOMAINS = "SUBDOMAINS"

    __str__ = str.__str__


ScopeOrStr: TypeAlias = Annotated[Scope | str, open_enum_validator(Scope)]
