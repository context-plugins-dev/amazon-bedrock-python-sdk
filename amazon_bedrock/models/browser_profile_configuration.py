from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BrowserProfileConfiguration(SdkBaseModel):
    profile_identifier: str = Field(alias="profileIdentifier")
    """The unique identifier of the browser profile. This identifier is used to reference the profile when starting new
    browser sessions or saving session data to the profile."""


class BrowserProfileConfigurationDict(TypedDict):
    profile_identifier: str
