from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SystemManagedBlock(SdkBaseModel):
    managed_by: str = Field(alias="managedBy")
    """The identifier of the system or process that manages this rule."""


class SystemManagedBlockDict(TypedDict):
    managed_by: str
