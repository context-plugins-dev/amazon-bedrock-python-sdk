from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_agent_core_browser_config import HarnessAgentCoreBrowserConfig, HarnessAgentCoreBrowserConfigDict
from .harness_agent_core_code_interpreter_config import (
    HarnessAgentCoreCodeInterpreterConfig,
    HarnessAgentCoreCodeInterpreterConfigDict,
)
from .harness_agent_core_gateway_config import HarnessAgentCoreGatewayConfig, HarnessAgentCoreGatewayConfigDict
from .harness_inline_function_config import HarnessInlineFunctionConfig, HarnessInlineFunctionConfigDict
from .harness_remote_mcp_config import HarnessRemoteMcpConfig, HarnessRemoteMcpConfigDict


class HarnessToolConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    remote_mcp: Optional[HarnessRemoteMcpConfig] = Field(default=UNSET, alias="remoteMcp")
    agent_core_browser: Optional[HarnessAgentCoreBrowserConfig] = Field(default=UNSET, alias="agentCoreBrowser")
    agent_core_gateway: Optional[HarnessAgentCoreGatewayConfig] = Field(default=UNSET, alias="agentCoreGateway")
    inline_function: Optional[HarnessInlineFunctionConfig] = Field(default=UNSET, alias="inlineFunction")
    agent_core_code_interpreter: Optional[HarnessAgentCoreCodeInterpreterConfig] = Field(
        default=UNSET, alias="agentCoreCodeInterpreter"
    )


class HarnessToolConfigurationDict(TypedDict):
    remote_mcp: NotRequired[HarnessRemoteMcpConfigDict]
    agent_core_browser: NotRequired[HarnessAgentCoreBrowserConfigDict]
    agent_core_gateway: NotRequired[HarnessAgentCoreGatewayConfigDict]
    inline_function: NotRequired[HarnessInlineFunctionConfigDict]
    agent_core_code_interpreter: NotRequired[HarnessAgentCoreCodeInterpreterConfigDict]
