from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest(SdkBaseModel):
    test_case_ids: Optional[list[str]] = Field(default=UNSET, alias="testCaseIds")
    """The list of test identifiers to run. If not provided, all tests for the policy are run."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request but doesn't return an error."""


class AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict(TypedDict):
    test_case_ids: NotRequired[list[str]]
    client_request_token: NotRequired[str]
