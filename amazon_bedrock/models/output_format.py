from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .output_format_structure import OutputFormatStructure, OutputFormatStructureDict


class OutputFormat(SdkBaseModel):
    type_: Literal["json_schema"] = Field(default="json_schema", alias="type")
    """The type of structured output format."""

    structure: OutputFormatStructure
    """Exactly one member is set."""


class OutputFormatDict(TypedDict):
    type_: Literal["json_schema"]
    structure: OutputFormatStructureDict
