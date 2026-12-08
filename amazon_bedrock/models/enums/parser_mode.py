from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParserMode(str, Enum):
    """Specifies whether to override the default parser Lambda function when parsing the raw foundation model output in
    the part of the agent sequence defined by the promptType. If you set the field as OVERRIDDEN, the overrideLambda
    field in the PromptOverrideConfiguration must be specified with the ARN of a Lambda function."""

    DEFAULT = "DEFAULT"
    OVERRIDDEN = "OVERRIDDEN"

    __str__ = str.__str__


ParserModeOrStr: TypeAlias = Annotated[ParserMode | str, open_enum_validator(ParserMode)]
