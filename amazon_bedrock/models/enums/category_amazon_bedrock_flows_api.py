from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryAmazonBedrockFlowsApi(str, Enum):
    """Specifies how input data flows between iterations in a DoWhile loop. LoopCondition - Controls whether the loop
    continues by evaluating condition expressions against the input data. Use this category to define the condition that
    determines if the loop should continue. ReturnValueToLoopStart - Defines data to pass back to the start of the
    loop's next iteration. Use this category for variables that you want to update for each loop iteration. ExitLoop -
    Defines the value that's available once the loop ends. Use this category to expose loop results to nodes outside the
    loop."""

    LOOP_CONDITION = "LoopCondition"
    RETURN_VALUE_TO_LOOP_START = "ReturnValueToLoopStart"
    EXIT_LOOP = "ExitLoop"

    __str__ = str.__str__


CategoryAmazonBedrockFlowsApiOrStr: TypeAlias = Annotated[
    CategoryAmazonBedrockFlowsApi | str, open_enum_validator(CategoryAmazonBedrockFlowsApi)
]
