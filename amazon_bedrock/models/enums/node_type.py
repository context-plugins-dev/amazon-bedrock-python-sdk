from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NodeType(str, Enum):
    """The type of the node in the flow that is requesting the input."""

    FLOW_INPUT_NODE = "FlowInputNode"
    FLOW_OUTPUT_NODE = "FlowOutputNode"
    LAMBDA_FUNCTION_NODE = "LambdaFunctionNode"
    KNOWLEDGE_BASE_NODE = "KnowledgeBaseNode"
    PROMPT_NODE = "PromptNode"
    CONDITION_NODE = "ConditionNode"
    LEX_NODE = "LexNode"

    __str__ = str.__str__


NodeTypeOrStr: TypeAlias = Annotated[NodeType | str, open_enum_validator(NodeType)]
