from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InstanceRequirements(SdkBaseModel):
    allowed_instance_types: list[str] = Field(alias="allowedInstanceTypes")
    """The list of allowed instance types. You can specify up to 30 instance types."""


class InstanceRequirementsDict(TypedDict):
    allowed_instance_types: list[str]
