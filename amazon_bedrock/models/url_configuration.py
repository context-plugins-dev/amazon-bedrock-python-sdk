from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .seed_url import SeedUrl, SeedUrlDict


class UrlConfiguration(SdkBaseModel):
    seed_urls: Optional[list[SeedUrl]] = Field(default=UNSET, alias="seedUrls")
    """One or more seed or starting point URLs."""


class UrlConfigurationDict(TypedDict):
    seed_urls: NotRequired[list[SeedUrlDict]]
