from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_automated_reasoning_policy_error import (
    CreateAutomatedReasoningPolicyErrorBody,
    create_automated_reasoning_policy_error_mapper,
)
from ..errors.delete_automated_reasoning_policy_error import (
    DeleteAutomatedReasoningPolicyErrorBody,
    delete_automated_reasoning_policy_error_mapper,
)
from ..errors.get_automated_reasoning_policy_error import (
    GetAutomatedReasoningPolicyErrorBody,
    get_automated_reasoning_policy_error_mapper,
)
from ..errors.list_automated_reasoning_policies_error import (
    ListAutomatedReasoningPoliciesErrorBody,
    list_automated_reasoning_policies_error_mapper,
)
from ..errors.update_automated_reasoning_policy_error import (
    UpdateAutomatedReasoningPolicyErrorBody,
    update_automated_reasoning_policy_error_mapper,
)
from ..models.automated_reasoning_policies_request import (
    AutomatedReasoningPoliciesRequest,
    AutomatedReasoningPoliciesRequestDict,
)
from ..models.automated_reasoning_policies_request_update_automated_reasoning_policy import (
    AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy,
    AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict,
)
from ..models.create_automated_reasoning_policy_response import CreateAutomatedReasoningPolicyResponse
from ..models.get_automated_reasoning_policy_response import GetAutomatedReasoningPolicyResponse
from ..models.list_automated_reasoning_policies_response import ListAutomatedReasoningPoliciesResponse
from ..models.update_automated_reasoning_policy_response import UpdateAutomatedReasoningPolicyResponse
from ..server.server import Server


class AutomatedReasoningPolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AutomatedReasoningPoliciesWithRawResponse(client, server, auth)

    def create_automated_reasoning_policy(
        self,
        *,
        body: AutomatedReasoningPoliciesRequest | AutomatedReasoningPoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAutomatedReasoningPolicyResponse:
        """Creates an Automated Reasoning policy for Amazon Bedrock Guardrails. Automated Reasoning policies use
        mathematical techniques to detect hallucinations, suggest corrections, and highlight unstated assumptions in the
        responses of your GenAI application. To create a policy, you upload a source document that describes the rules
        that you're encoding. Automated Reasoning extracts important concepts from the source document that will become
        variables in the policy and infers policy rules.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_automated_reasoning_policy(body=body, request_options=request_options)
        )

    def delete_automated_reasoning_policy(
        self, policy_arn: str, *, force: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an Automated Reasoning policy or policy version. This operation is idempotent. If you delete a policy
        more than once, each call succeeds. Deleting a policy removes it permanently and cannot be undone.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to delete.
            force: Specifies whether to force delete the automated reasoning policy even if it has active resources.
                When false, Amazon Bedrock validates if all artifacts have been deleted (e.g. policy version, test case,
                test result) for a policy before deletion. When true, Amazon Bedrock will delete the policy and all its
                artifacts without validation. Default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceInUseException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_automated_reasoning_policy(
                policy_arn, force=force, request_options=request_options
            ),
        )

    def get_automated_reasoning_policy(
        self, policy_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyResponse:
        """Retrieves details about an Automated Reasoning policy or policy version. Returns information including the
        policy definition, metadata, and timestamps.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to retrieve. Can be either the
                unversioned ARN for the draft policy or an ARN for a specific policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_automated_reasoning_policy(policy_arn, request_options=request_options)
        )

    def list_automated_reasoning_policies(
        self,
        *,
        policy_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAutomatedReasoningPoliciesResponse:
        """Lists all Automated Reasoning policies in your account, with optional filtering by policy ARN. This helps you
        manage and discover existing policies.

        Args:
            policy_arn: Optional filter to list only the policy versions with the specified Amazon Resource Name (ARN).
                If not provided, the DRAFT versions for all policies are listed.
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of policies to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_automated_reasoning_policies(
                policy_arn=policy_arn, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_automated_reasoning_policy(
        self,
        policy_arn: str,
        *,
        body: (
            AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy
            | AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAutomatedReasoningPolicyResponse:
        """Updates an existing Automated Reasoning policy with new rules, variables, or configuration. This creates a
        new version of the policy while preserving the previous version.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to update. This must be the ARN
                of a draft policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; TooManyTagsException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_automated_reasoning_policy(
                policy_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AutomatedReasoningPoliciesWithRawResponse:
        return self._with_raw_response


class AsyncAutomatedReasoningPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAutomatedReasoningPoliciesWithRawResponse(client, server, auth)

    async def create_automated_reasoning_policy(
        self,
        *,
        body: AutomatedReasoningPoliciesRequest | AutomatedReasoningPoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAutomatedReasoningPolicyResponse:
        """Creates an Automated Reasoning policy for Amazon Bedrock Guardrails. Automated Reasoning policies use
        mathematical techniques to detect hallucinations, suggest corrections, and highlight unstated assumptions in the
        responses of your GenAI application. To create a policy, you upload a source document that describes the rules
        that you're encoding. Automated Reasoning extracts important concepts from the source document that will become
        variables in the policy and infers policy rules.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_automated_reasoning_policy(body=body, request_options=request_options)
        )

    async def delete_automated_reasoning_policy(
        self, policy_arn: str, *, force: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an Automated Reasoning policy or policy version. This operation is idempotent. If you delete a policy
        more than once, each call succeeds. Deleting a policy removes it permanently and cannot be undone.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to delete.
            force: Specifies whether to force delete the automated reasoning policy even if it has active resources.
                When false, Amazon Bedrock validates if all artifacts have been deleted (e.g. policy version, test case,
                test result) for a policy before deletion. When true, Amazon Bedrock will delete the policy and all its
                artifacts without validation. Default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceInUseException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_automated_reasoning_policy(
                policy_arn, force=force, request_options=request_options
            ),
        )

    async def get_automated_reasoning_policy(
        self, policy_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyResponse:
        """Retrieves details about an Automated Reasoning policy or policy version. Returns information including the
        policy definition, metadata, and timestamps.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to retrieve. Can be either the
                unversioned ARN for the draft policy or an ARN for a specific policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_automated_reasoning_policy(policy_arn, request_options=request_options)
        )

    async def list_automated_reasoning_policies(
        self,
        *,
        policy_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAutomatedReasoningPoliciesResponse:
        """Lists all Automated Reasoning policies in your account, with optional filtering by policy ARN. This helps you
        manage and discover existing policies.

        Args:
            policy_arn: Optional filter to list only the policy versions with the specified Amazon Resource Name (ARN).
                If not provided, the DRAFT versions for all policies are listed.
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of policies to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_automated_reasoning_policies(
                policy_arn=policy_arn, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_automated_reasoning_policy(
        self,
        policy_arn: str,
        *,
        body: (
            AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy
            | AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAutomatedReasoningPolicyResponse:
        """Updates an existing Automated Reasoning policy with new rules, variables, or configuration. This creates a
        new version of the policy while preserving the previous version.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to update. This must be the ARN
                of a draft policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; TooManyTagsException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_automated_reasoning_policy(
                policy_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAutomatedReasoningPoliciesWithRawResponse:
        return self._with_raw_response


class AutomatedReasoningPoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_automated_reasoning_policy(
        self,
        *,
        body: AutomatedReasoningPoliciesRequest | AutomatedReasoningPoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAutomatedReasoningPolicyResponse, CreateAutomatedReasoningPolicyErrorBody]:
        """Creates an Automated Reasoning policy for Amazon Bedrock Guardrails. Automated Reasoning policies use
        mathematical techniques to detect hallucinations, suggest corrections, and highlight unstated assumptions in the
        responses of your GenAI application. To create a policy, you upload a source document that describes the rules
        that you're encoding. Automated Reasoning extracts important concepts from the source document that will become
        variables in the policy and infers policy rules.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AutomatedReasoningPoliciesRequest | AutomatedReasoningPoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAutomatedReasoningPolicyResponse],
            error_mapper=create_automated_reasoning_policy_error_mapper,
            request_options=request_options,
        )

    def delete_automated_reasoning_policy(
        self, policy_arn: str, *, force: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyErrorBody]:
        """Deletes an Automated Reasoning policy or policy version. This operation is idempotent. If you delete a policy
        more than once, each call succeeds. Deleting a policy removes it permanently and cannot be undone.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to delete.
            force: Specifies whether to force delete the automated reasoning policy even if it has active resources.
                When false, Amazon Bedrock validates if all artifacts have been deleted (e.g. policy version, test case,
                test result) for a policy before deletion. When true, Amazon Bedrock will delete the policy and all its
                artifacts without validation. Default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            query_params=[param[bool | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_automated_reasoning_policy_error_mapper,
            request_options=request_options,
        )

    def get_automated_reasoning_policy(
        self, policy_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyResponse, GetAutomatedReasoningPolicyErrorBody]:
        """Retrieves details about an Automated Reasoning policy or policy version. Returns information including the
        policy definition, metadata, and timestamps.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to retrieve. Can be either the
                unversioned ARN for the draft policy or an ARN for a specific policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutomatedReasoningPolicyResponse],
            error_mapper=get_automated_reasoning_policy_error_mapper,
            request_options=request_options,
        )

    def list_automated_reasoning_policies(
        self,
        *,
        policy_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAutomatedReasoningPoliciesResponse, ListAutomatedReasoningPoliciesErrorBody]:
        """Lists all Automated Reasoning policies in your account, with optional filtering by policy ARN. This helps you
        manage and discover existing policies.

        Args:
            policy_arn: Optional filter to list only the policy versions with the specified Amazon Resource Name (ARN).
                If not provided, the DRAFT versions for all policies are listed.
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of policies to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies"
            ),
            query_params=[
                param[str | None]("policyArn", policy_arn),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAutomatedReasoningPoliciesResponse],
            error_mapper=list_automated_reasoning_policies_error_mapper,
            request_options=request_options,
        )

    def update_automated_reasoning_policy(
        self,
        policy_arn: str,
        *,
        body: (
            AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy
            | AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAutomatedReasoningPolicyResponse, UpdateAutomatedReasoningPolicyErrorBody]:
        """Updates an existing Automated Reasoning policy with new rules, variables, or configuration. This creates a
        new version of the policy while preserving the previous version.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to update. This must be the ARN
                of a draft policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy
                    | AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAutomatedReasoningPolicyResponse],
            error_mapper=update_automated_reasoning_policy_error_mapper,
            request_options=request_options,
        )


class AsyncAutomatedReasoningPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_automated_reasoning_policy(
        self,
        *,
        body: AutomatedReasoningPoliciesRequest | AutomatedReasoningPoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAutomatedReasoningPolicyResponse, CreateAutomatedReasoningPolicyErrorBody]:
        """Creates an Automated Reasoning policy for Amazon Bedrock Guardrails. Automated Reasoning policies use
        mathematical techniques to detect hallucinations, suggest corrections, and highlight unstated assumptions in the
        responses of your GenAI application. To create a policy, you upload a source document that describes the rules
        that you're encoding. Automated Reasoning extracts important concepts from the source document that will become
        variables in the policy and infers policy rules.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AutomatedReasoningPoliciesRequest | AutomatedReasoningPoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAutomatedReasoningPolicyResponse],
            error_mapper=create_automated_reasoning_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_automated_reasoning_policy(
        self, policy_arn: str, *, force: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyErrorBody]:
        """Deletes an Automated Reasoning policy or policy version. This operation is idempotent. If you delete a policy
        more than once, each call succeeds. Deleting a policy removes it permanently and cannot be undone.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to delete.
            force: Specifies whether to force delete the automated reasoning policy even if it has active resources.
                When false, Amazon Bedrock validates if all artifacts have been deleted (e.g. policy version, test case,
                test result) for a policy before deletion. When true, Amazon Bedrock will delete the policy and all its
                artifacts without validation. Default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            query_params=[param[bool | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_automated_reasoning_policy_error_mapper,
            request_options=request_options,
        )

    async def get_automated_reasoning_policy(
        self, policy_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyResponse, GetAutomatedReasoningPolicyErrorBody]:
        """Retrieves details about an Automated Reasoning policy or policy version. Returns information including the
        policy definition, metadata, and timestamps.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to retrieve. Can be either the
                unversioned ARN for the draft policy or an ARN for a specific policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutomatedReasoningPolicyResponse],
            error_mapper=get_automated_reasoning_policy_error_mapper,
            request_options=request_options,
        )

    async def list_automated_reasoning_policies(
        self,
        *,
        policy_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAutomatedReasoningPoliciesResponse, ListAutomatedReasoningPoliciesErrorBody]:
        """Lists all Automated Reasoning policies in your account, with optional filtering by policy ARN. This helps you
        manage and discover existing policies.

        Args:
            policy_arn: Optional filter to list only the policy versions with the specified Amazon Resource Name (ARN).
                If not provided, the DRAFT versions for all policies are listed.
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of policies to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies"
            ),
            query_params=[
                param[str | None]("policyArn", policy_arn),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAutomatedReasoningPoliciesResponse],
            error_mapper=list_automated_reasoning_policies_error_mapper,
            request_options=request_options,
        )

    async def update_automated_reasoning_policy(
        self,
        policy_arn: str,
        *,
        body: (
            AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy
            | AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAutomatedReasoningPolicyResponse, UpdateAutomatedReasoningPolicyErrorBody]:
        """Updates an existing Automated Reasoning policy with new rules, variables, or configuration. This creates a
        new version of the policy while preserving the previous version.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to update. This must be the ARN
                of a draft policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy
                    | AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAutomatedReasoningPolicyResponse],
            error_mapper=update_automated_reasoning_policy_error_mapper,
            request_options=request_options,
        )
