from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TestRunResult(str, Enum):
    """The overall result of the test run, indicating whether the policy passed or failed validation."""

    PASSED = "PASSED"
    FAILED = "FAILED"

    __str__ = str.__str__


TestRunResultOrStr: TypeAlias = Annotated[TestRunResult | str, open_enum_validator(TestRunResult)]
