from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyIngestContentAnnotation(SdkBaseModel):
    content: str
    """The new content to be analyzed and incorporated into the policy, such as additional documents or rule
    descriptions."""


class AutomatedReasoningPolicyIngestContentAnnotationDict(TypedDict):
    content: str
