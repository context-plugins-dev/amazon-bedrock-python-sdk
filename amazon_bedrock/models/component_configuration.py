from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ComponentConfiguration(SdkBaseModel):
    configuration: dict[str, Any]
    """The configuration values as a flexible JSON document."""


class ComponentConfigurationDict(TypedDict):
    configuration: dict[str, Any]
