from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_flow_node_configuration import AgentFlowNodeConfiguration, AgentFlowNodeConfigurationDict
from .condition_flow_node_configuration import ConditionFlowNodeConfiguration, ConditionFlowNodeConfigurationDict
from .inline_code_flow_node_configuration import InlineCodeFlowNodeConfiguration, InlineCodeFlowNodeConfigurationDict
from .knowledge_base_flow_node_configuration import (
    KnowledgeBaseFlowNodeConfiguration,
    KnowledgeBaseFlowNodeConfigurationDict,
)
from .lambda_function_flow_node_configuration import (
    LambdaFunctionFlowNodeConfiguration,
    LambdaFunctionFlowNodeConfigurationDict,
)
from .lex_flow_node_configuration import LexFlowNodeConfiguration, LexFlowNodeConfigurationDict
from .loop_controller_flow_node_configuration import (
    LoopControllerFlowNodeConfiguration,
    LoopControllerFlowNodeConfigurationDict,
)
from .loop_flow_node_configuration import LoopFlowNodeConfiguration, LoopFlowNodeConfigurationDict
from .prompt_flow_node_configuration import PromptFlowNodeConfiguration, PromptFlowNodeConfigurationDict
from .retrieval_flow_node_configuration import RetrievalFlowNodeConfiguration, RetrievalFlowNodeConfigurationDict
from .storage_flow_node_configuration import StorageFlowNodeConfiguration, StorageFlowNodeConfigurationDict


class FlowNodeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    input: Optional[dict[str, Any]] = UNSET
    output: Optional[dict[str, Any]] = UNSET
    knowledge_base: Optional[KnowledgeBaseFlowNodeConfiguration] = Field(default=UNSET, alias="knowledgeBase")
    condition: Optional[ConditionFlowNodeConfiguration] = UNSET
    lex: Optional[LexFlowNodeConfiguration] = UNSET
    prompt: Optional[PromptFlowNodeConfiguration] = UNSET
    lambda_function: Optional[LambdaFunctionFlowNodeConfiguration] = Field(default=UNSET, alias="lambdaFunction")
    storage: Optional[StorageFlowNodeConfiguration] = UNSET
    agent: Optional[AgentFlowNodeConfiguration] = UNSET
    retrieval: Optional[RetrievalFlowNodeConfiguration] = UNSET
    iterator: Optional[dict[str, Any]] = UNSET
    collector: Optional[dict[str, Any]] = UNSET
    inline_code: Optional[InlineCodeFlowNodeConfiguration] = Field(default=UNSET, alias="inlineCode")
    loop: Optional[LoopFlowNodeConfiguration] = UNSET
    loop_input: Optional[dict[str, Any]] = Field(default=UNSET, alias="loopInput")
    loop_controller: Optional[LoopControllerFlowNodeConfiguration] = Field(default=UNSET, alias="loopController")


class FlowNodeConfigurationDict(TypedDict):
    input: NotRequired[dict[str, Any]]
    output: NotRequired[dict[str, Any]]
    knowledge_base: NotRequired[KnowledgeBaseFlowNodeConfigurationDict]
    condition: NotRequired[ConditionFlowNodeConfigurationDict]
    lex: NotRequired[LexFlowNodeConfigurationDict]
    prompt: NotRequired[PromptFlowNodeConfigurationDict]
    lambda_function: NotRequired[LambdaFunctionFlowNodeConfigurationDict]
    storage: NotRequired[StorageFlowNodeConfigurationDict]
    agent: NotRequired[AgentFlowNodeConfigurationDict]
    retrieval: NotRequired[RetrievalFlowNodeConfigurationDict]
    iterator: NotRequired[dict[str, Any]]
    collector: NotRequired[dict[str, Any]]
    inline_code: NotRequired[InlineCodeFlowNodeConfigurationDict]
    loop: NotRequired[LoopFlowNodeConfigurationDict]
    loop_input: NotRequired[dict[str, Any]]
    loop_controller: NotRequired[LoopControllerFlowNodeConfigurationDict]
