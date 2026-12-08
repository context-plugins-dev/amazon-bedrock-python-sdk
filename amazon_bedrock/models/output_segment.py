from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.custom_output_status import CustomOutputStatusOrStr


class OutputSegment(SdkBaseModel):
    custom_output_status: Optional[CustomOutputStatusOrStr] = Field(default=UNSET, alias="customOutputStatus")
    """Status of blueprint match"""

    custom_output: Optional[str] = Field(default=UNSET, alias="customOutput")
    """Custom output response"""

    standard_output: Optional[str] = Field(default=UNSET, alias="standardOutput")
    """Standard output response"""


class OutputSegmentDict(TypedDict):
    custom_output_status: NotRequired[CustomOutputStatusOrStr]
    custom_output: NotRequired[str]
    standard_output: NotRequired[str]
