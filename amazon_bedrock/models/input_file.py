from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.use_case import UseCaseOrStr
from .file_source import FileSource, FileSourceDict


class InputFile(SdkBaseModel):
    name: str
    """The name of the source file."""

    source: FileSource
    use_case: UseCaseOrStr = Field(alias="useCase")
    """Specifies how the source files will be used by the code interpreter."""


class InputFileDict(TypedDict):
    name: str
    source: FileSourceDict
    use_case: UseCaseOrStr
