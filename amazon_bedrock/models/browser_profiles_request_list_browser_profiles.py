from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BrowserProfilesRequestListBrowserProfiles(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the browser profile to filter results by."""


class BrowserProfilesRequestListBrowserProfilesDict(TypedDict):
    name: NotRequired[str]
