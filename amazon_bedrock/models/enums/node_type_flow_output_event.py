from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NodeTypeFlowOutputEvent(str, Enum):
    """The type of the node that the output is from."""

    FLOW_INPUT_NODE = "FlowInputNode"
    FLOW_OUTPUT_NODE = "FlowOutputNode"
    LAMBDA_FUNCTION_NODE = "LambdaFunctionNode"
    KNOWLEDGE_BASE_NODE = "KnowledgeBaseNode"
    PROMPT_NODE = "PromptNode"
    CONDITION_NODE = "ConditionNode"
    LEX_NODE = "LexNode"

    __str__ = str.__str__


NodeTypeFlowOutputEventOrStr: TypeAlias = Annotated[
    NodeTypeFlowOutputEvent | str, open_enum_validator(NodeTypeFlowOutputEvent)
]
