from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetCustomModelDeploymentResponse(str, Enum):
    """The status of the custom model deployment. Possible values are: CREATING - The deployment is being set up and
    prepared for inference. ACTIVE - The deployment is ready and available for inference requests. FAILED - The
    deployment failed to be created or became unavailable."""

    CREATING = "Creating"
    ACTIVE = "Active"
    FAILED = "Failed"

    __str__ = str.__str__


StatusGetCustomModelDeploymentResponseOrStr: TypeAlias = Annotated[
    StatusGetCustomModelDeploymentResponse | str, open_enum_validator(StatusGetCustomModelDeploymentResponse)
]
