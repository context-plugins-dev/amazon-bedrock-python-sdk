from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CedarPolicy(SdkBaseModel):
    statement: str
    """The Cedar policy statement that defines the authorization logic. This statement follows Cedar syntax and
    specifies principals, actions, resources, and conditions that determine when access should be allowed or denied."""


class CedarPolicyDict(TypedDict):
    statement: str
