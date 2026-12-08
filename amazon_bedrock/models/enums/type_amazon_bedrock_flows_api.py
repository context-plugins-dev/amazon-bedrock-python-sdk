from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockFlowsApi(str, Enum):
    """The type of node. This value must match the name of the key that you provide in the configuration you provide in
    the FlowNodeConfiguration field."""

    INPUT = "Input"
    OUTPUT = "Output"
    KNOWLEDGE_BASE = "KnowledgeBase"
    CONDITION = "Condition"
    LEX = "Lex"
    PROMPT = "Prompt"
    LAMBDA_FUNCTION = "LambdaFunction"
    STORAGE = "Storage"
    AGENT = "Agent"
    RETRIEVAL = "Retrieval"
    ITERATOR = "Iterator"
    COLLECTOR = "Collector"
    INLINE_CODE = "InlineCode"
    LOOP = "Loop"
    LOOP_INPUT = "LoopInput"
    LOOP_CONTROLLER = "LoopController"

    __str__ = str.__str__


TypeAmazonBedrockFlowsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockFlowsApi | str, open_enum_validator(TypeAmazonBedrockFlowsApi)
]
