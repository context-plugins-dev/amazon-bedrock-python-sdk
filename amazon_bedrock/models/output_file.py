from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutputFile(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the file containing response from code interpreter."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of file that contains response from the code interpreter."""

    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """The byte count of files that contains response from code interpreter."""


class OutputFileDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    bytes_: NotRequired[str]
