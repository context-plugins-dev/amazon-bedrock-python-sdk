from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .validator import Validator, ValidatorDict


class ValidationDataConfig(SdkBaseModel):
    validators: list[Validator]
    """Information about the validators."""


class ValidationDataConfigDict(TypedDict):
    validators: list[ValidatorDict]
