from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuntimeAmazonBedrockRuntimesApi(str, Enum):
    """The runtime environment for executing the agent code. Specify the programming language and version to use for the
    agent runtime. For valid values, see the list of supported runtimes."""

    PYTHON_3_10 = "PYTHON_3_10"
    PYTHON_3_11 = "PYTHON_3_11"
    PYTHON_3_12 = "PYTHON_3_12"
    PYTHON_3_13 = "PYTHON_3_13"
    PYTHON_3_14 = "PYTHON_3_14"
    NODE_22 = "NODE_22"

    __str__ = str.__str__


RuntimeAmazonBedrockRuntimesApiOrStr: TypeAlias = Annotated[
    RuntimeAmazonBedrockRuntimesApi | str, open_enum_validator(RuntimeAmazonBedrockRuntimesApi)
]
