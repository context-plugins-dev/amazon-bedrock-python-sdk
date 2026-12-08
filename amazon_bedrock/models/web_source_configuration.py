from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .url_configuration import UrlConfiguration, UrlConfigurationDict


class WebSourceConfiguration(SdkBaseModel):
    url_configuration: UrlConfiguration = Field(alias="urlConfiguration")


class WebSourceConfigurationDict(TypedDict):
    url_configuration: UrlConfigurationDict
