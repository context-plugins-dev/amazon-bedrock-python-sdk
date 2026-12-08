from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .output_file import OutputFile, OutputFileDict


class InlineAgentFilePart(SdkBaseModel):
    files: Optional[list[OutputFile]] = UNSET
    """Files containing intermediate response for the user."""


class InlineAgentFilePartDict(TypedDict):
    files: NotRequired[list[OutputFileDict]]
