from __future__ import annotations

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
from ..errors.create_policy_error import CreatePolicyErrorBody, create_policy_error_mapper
from ..errors.delete_policy_error import DeletePolicyErrorBody, delete_policy_error_mapper
from ..errors.get_policy_error import GetPolicyErrorBody, get_policy_error_mapper
from ..errors.list_policies_error import ListPoliciesErrorBody, list_policies_error_mapper
from ..errors.update_policy_error import UpdatePolicyErrorBody, update_policy_error_mapper
from ..models.create_policy_response import CreatePolicyResponse
from ..models.delete_policy_response import DeletePolicyResponse
from ..models.get_policy_response import GetPolicyResponse
from ..models.list_policies_response import ListPoliciesResponse
from ..models.policy_engines_policies_request import PolicyEnginesPoliciesRequest, PolicyEnginesPoliciesRequestDict
from ..models.policy_engines_policies_request_update_policy import (
    PolicyEnginesPoliciesRequestUpdatePolicy,
    PolicyEnginesPoliciesRequestUpdatePolicyDict,
)
from ..models.update_policy_response import UpdatePolicyResponse
from ..server.server import Server


class Policies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PoliciesWithRawResponse(client, server, auth)

    def create_policy(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesPoliciesRequest | PolicyEnginesPoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePolicyResponse:
        """Creates a policy within the AgentCore Policy system. Policies provide real-time, deterministic control over
        agentic interactions with AgentCore Gateway. Using Cedar or Dogwood, you can define fine-grained policies that
        specify which interactions with Gateway tools are permitted based on input parameters and OAuth claims, ensuring
        agents operate within defined boundaries and business rules. The policy is validated during creation against the
        Cedar schema generated from the Gateway's tools' input schemas, which defines the available tools, their
        parameters, and expected data types. This is an asynchronous operation. Use the GetPolicy operation to poll the
        status field to track completion. If the new policy is a temporal policy, creating it invalidates the policy
        engine's active temporal sessions. For more information about temporal policy sessions, see session-based
        temporal policies. The policy engine returns an HTTP 409 ConflictException to in-flight sessions. To resume, you
        must start a new session with a new session ID.

        Args:
            policy_engine_id: The identifier of the policy engine which contains this policy. Policy engines group
                related policies and provide the execution context for policy evaluation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_policy(policy_engine_id, body=body, request_options=request_options)
        )

    def delete_policy(
        self, policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeletePolicyResponse:
        """Deletes an existing policy from the AgentCore Policy system. Once deleted, the policy can no longer be used
        for agent behavior control and all references to it become invalid. This is an asynchronous operation. Use the
        GetPolicy operation to poll the status field to track completion.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be deleted. This ensures
                the policy is deleted from the correct policy engine context.
            policy_id: The unique identifier of the policy to be deleted. This must be a valid policy ID that exists
                within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_policy(policy_engine_id, policy_id, request_options=request_options)
        )

    def get_policy(
        self, policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicyResponse:
        """Retrieves detailed information about a specific policy within the AgentCore Policy system. This operation
        returns the complete policy definition, metadata, and current status, allowing administrators to review and
        manage policy configurations.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be retrieved.
            policy_id: The unique identifier of the policy to be retrieved. This must be a valid policy ID that exists
                within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_policy(policy_engine_id, policy_id, request_options=request_options))

    def list_policies(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        target_resource_scope: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPoliciesResponse:
        """Retrieves a list of policies within the AgentCore Policy engine. This operation supports pagination and
        filtering to help administrators manage and discover policies across policy engines. Results can be filtered by
        policy engine or resource associations.

        Args:
            policy_engine_id: The identifier of the policy engine whose policies to retrieve.
            next_token: A pagination token returned from a previous ListPolicies call. Use this token to retrieve the
                next page of results when the response is paginated.
            max_results: The maximum number of policies to return in a single response. If not specified, the default is
                10 policies per page, with a maximum of 100 per page.
            target_resource_scope: Optional filter to list policies that apply to a specific resource scope or resource
                type. This helps narrow down policy results to those relevant for particular Amazon Web Services
                resources, agent tools, or operational contexts within the policy engine ecosystem.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_policies(
                policy_engine_id,
                next_token=next_token,
                max_results=max_results,
                target_resource_scope=target_resource_scope,
                request_options=request_options,
            ),
        )

    def update_policy(
        self,
        policy_engine_id: str,
        policy_id: str,
        *,
        body: PolicyEnginesPoliciesRequestUpdatePolicy | PolicyEnginesPoliciesRequestUpdatePolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePolicyResponse:
        """Updates an existing policy within the AgentCore Policy system. This operation allows modification of the
        policy description and definition while maintaining the policy's identity. The updated policy is validated
        against the Cedar schema before being applied. This is an asynchronous operation. Use the GetPolicy operation to
        poll the status field to track completion. If the updated policy is a temporal policy, the policy engine
        invalidates all active temporal sessions. If the update adds or removes temporal operators, the policy engine
        also invalidates active temporal sessions. For more information about temporal policy sessions, see
        session-based temporal policies. The policy engine returns an HTTP 409 ConflictException to in-flight sessions.
        To resume, you must start a new session with a new session ID.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be updated. This ensures
                the policy is updated within the correct policy engine context.
            policy_id: The unique identifier of the policy to be updated. This must be a valid policy ID that exists
                within the specified policy engine.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_policy(
                policy_engine_id, policy_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PoliciesWithRawResponse:
        return self._with_raw_response


class AsyncPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPoliciesWithRawResponse(client, server, auth)

    async def create_policy(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesPoliciesRequest | PolicyEnginesPoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePolicyResponse:
        """Creates a policy within the AgentCore Policy system. Policies provide real-time, deterministic control over
        agentic interactions with AgentCore Gateway. Using Cedar or Dogwood, you can define fine-grained policies that
        specify which interactions with Gateway tools are permitted based on input parameters and OAuth claims, ensuring
        agents operate within defined boundaries and business rules. The policy is validated during creation against the
        Cedar schema generated from the Gateway's tools' input schemas, which defines the available tools, their
        parameters, and expected data types. This is an asynchronous operation. Use the GetPolicy operation to poll the
        status field to track completion. If the new policy is a temporal policy, creating it invalidates the policy
        engine's active temporal sessions. For more information about temporal policy sessions, see session-based
        temporal policies. The policy engine returns an HTTP 409 ConflictException to in-flight sessions. To resume, you
        must start a new session with a new session ID.

        Args:
            policy_engine_id: The identifier of the policy engine which contains this policy. Policy engines group
                related policies and provide the execution context for policy evaluation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_policy(policy_engine_id, body=body, request_options=request_options)
        )

    async def delete_policy(
        self, policy_engine_id: str, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeletePolicyResponse:
        """Deletes an existing policy from the AgentCore Policy system. Once deleted, the policy can no longer be used
        for agent behavior control and all references to it become invalid. This is an asynchronous operation. Use the
        GetPolicy operation to poll the status field to track completion.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be deleted. This ensures
                the policy is deleted from the correct policy engine context.
            policy_id: The unique identifier of the policy to be deleted. This must be a valid policy ID that exists
                within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_policy(policy_engine_id, policy_id, request_options=request_options)
        )

    async def get_policy(
        self, policy_engine_id: str, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicyResponse:
        """Retrieves detailed information about a specific policy within the AgentCore Policy system. This operation
        returns the complete policy definition, metadata, and current status, allowing administrators to review and
        manage policy configurations.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be retrieved.
            policy_id: The unique identifier of the policy to be retrieved. This must be a valid policy ID that exists
                within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_policy(policy_engine_id, policy_id, request_options=request_options)
        )

    async def list_policies(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        target_resource_scope: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPoliciesResponse:
        """Retrieves a list of policies within the AgentCore Policy engine. This operation supports pagination and
        filtering to help administrators manage and discover policies across policy engines. Results can be filtered by
        policy engine or resource associations.

        Args:
            policy_engine_id: The identifier of the policy engine whose policies to retrieve.
            next_token: A pagination token returned from a previous ListPolicies call. Use this token to retrieve the
                next page of results when the response is paginated.
            max_results: The maximum number of policies to return in a single response. If not specified, the default is
                10 policies per page, with a maximum of 100 per page.
            target_resource_scope: Optional filter to list policies that apply to a specific resource scope or resource
                type. This helps narrow down policy results to those relevant for particular Amazon Web Services
                resources, agent tools, or operational contexts within the policy engine ecosystem.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_policies(
                policy_engine_id,
                next_token=next_token,
                max_results=max_results,
                target_resource_scope=target_resource_scope,
                request_options=request_options,
            ),
        )

    async def update_policy(
        self,
        policy_engine_id: str,
        policy_id: str,
        *,
        body: PolicyEnginesPoliciesRequestUpdatePolicy | PolicyEnginesPoliciesRequestUpdatePolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePolicyResponse:
        """Updates an existing policy within the AgentCore Policy system. This operation allows modification of the
        policy description and definition while maintaining the policy's identity. The updated policy is validated
        against the Cedar schema before being applied. This is an asynchronous operation. Use the GetPolicy operation to
        poll the status field to track completion. If the updated policy is a temporal policy, the policy engine
        invalidates all active temporal sessions. If the update adds or removes temporal operators, the policy engine
        also invalidates active temporal sessions. For more information about temporal policy sessions, see
        session-based temporal policies. The policy engine returns an HTTP 409 ConflictException to in-flight sessions.
        To resume, you must start a new session with a new session ID.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be updated. This ensures
                the policy is updated within the correct policy engine context.
            policy_id: The unique identifier of the policy to be updated. This must be a valid policy ID that exists
                within the specified policy engine.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_policy(
                policy_engine_id, policy_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPoliciesWithRawResponse:
        return self._with_raw_response


class PoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_policy(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesPoliciesRequest | PolicyEnginesPoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyResponse, CreatePolicyErrorBody]:
        """Creates a policy within the AgentCore Policy system. Policies provide real-time, deterministic control over
        agentic interactions with AgentCore Gateway. Using Cedar or Dogwood, you can define fine-grained policies that
        specify which interactions with Gateway tools are permitted based on input parameters and OAuth claims, ensuring
        agents operate within defined boundaries and business rules. The policy is validated during creation against the
        Cedar schema generated from the Gateway's tools' input schemas, which defines the available tools, their
        parameters, and expected data types. This is an asynchronous operation. Use the GetPolicy operation to poll the
        status field to track completion. If the new policy is a temporal policy, creating it invalidates the policy
        engine's active temporal sessions. For more information about temporal policy sessions, see session-based
        temporal policies. The policy engine returns an HTTP 409 ConflictException to in-flight sessions. To resume, you
        must start a new session with a new session ID.

        Args:
            policy_engine_id: The identifier of the policy engine which contains this policy. Policy engines group
                related policies and provide the execution context for policy evaluation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyEnginesPoliciesRequest | PolicyEnginesPoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePolicyResponse],
            error_mapper=create_policy_error_mapper,
            request_options=request_options,
        )

    def delete_policy(
        self, policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePolicyResponse, DeletePolicyErrorBody]:
        """Deletes an existing policy from the AgentCore Policy system. Once deleted, the policy can no longer be used
        for agent behavior control and all references to it become invalid. This is an asynchronous operation. Use the
        GetPolicy operation to poll the status field to track completion.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be deleted. This ensures
                the policy is deleted from the correct policy engine context.
            policy_id: The unique identifier of the policy to be deleted. This must be a valid policy ID that exists
                within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies/{policyId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id), param[str]("policyId", policy_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePolicyResponse],
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    def get_policy(
        self, policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyResponse, GetPolicyErrorBody]:
        """Retrieves detailed information about a specific policy within the AgentCore Policy system. This operation
        returns the complete policy definition, metadata, and current status, allowing administrators to review and
        manage policy configurations.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be retrieved.
            policy_id: The unique identifier of the policy to be retrieved. This must be a valid policy ID that exists
                within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies/{policyId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id), param[str]("policyId", policy_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyResponse],
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    def list_policies(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        target_resource_scope: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPoliciesResponse, ListPoliciesErrorBody]:
        """Retrieves a list of policies within the AgentCore Policy engine. This operation supports pagination and
        filtering to help administrators manage and discover policies across policy engines. Results can be filtered by
        policy engine or resource associations.

        Args:
            policy_engine_id: The identifier of the policy engine whose policies to retrieve.
            next_token: A pagination token returned from a previous ListPolicies call. Use this token to retrieve the
                next page of results when the response is paginated.
            max_results: The maximum number of policies to return in a single response. If not specified, the default is
                10 policies per page, with a maximum of 100 per page.
            target_resource_scope: Optional filter to list policies that apply to a specific resource scope or resource
                type. This helps narrow down policy results to those relevant for particular Amazon Web Services
                resources, agent tools, or operational contexts within the policy engine ecosystem.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("targetResourceScope", target_resource_scope),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPoliciesResponse],
            error_mapper=list_policies_error_mapper,
            request_options=request_options,
        )

    def update_policy(
        self,
        policy_engine_id: str,
        policy_id: str,
        *,
        body: PolicyEnginesPoliciesRequestUpdatePolicy | PolicyEnginesPoliciesRequestUpdatePolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePolicyResponse, UpdatePolicyErrorBody]:
        """Updates an existing policy within the AgentCore Policy system. This operation allows modification of the
        policy description and definition while maintaining the policy's identity. The updated policy is validated
        against the Cedar schema before being applied. This is an asynchronous operation. Use the GetPolicy operation to
        poll the status field to track completion. If the updated policy is a temporal policy, the policy engine
        invalidates all active temporal sessions. If the update adds or removes temporal operators, the policy engine
        also invalidates active temporal sessions. For more information about temporal policy sessions, see
        session-based temporal policies. The policy engine returns an HTTP 409 ConflictException to in-flight sessions.
        To resume, you must start a new session with a new session ID.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be updated. This ensures
                the policy is updated within the correct policy engine context.
            policy_id: The unique identifier of the policy to be updated. This must be a valid policy ID that exists
                within the specified policy engine.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies/{policyId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id), param[str]("policyId", policy_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PolicyEnginesPoliciesRequestUpdatePolicy | PolicyEnginesPoliciesRequestUpdatePolicyDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePolicyResponse],
            error_mapper=update_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_policy(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesPoliciesRequest | PolicyEnginesPoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyResponse, CreatePolicyErrorBody]:
        """Creates a policy within the AgentCore Policy system. Policies provide real-time, deterministic control over
        agentic interactions with AgentCore Gateway. Using Cedar or Dogwood, you can define fine-grained policies that
        specify which interactions with Gateway tools are permitted based on input parameters and OAuth claims, ensuring
        agents operate within defined boundaries and business rules. The policy is validated during creation against the
        Cedar schema generated from the Gateway's tools' input schemas, which defines the available tools, their
        parameters, and expected data types. This is an asynchronous operation. Use the GetPolicy operation to poll the
        status field to track completion. If the new policy is a temporal policy, creating it invalidates the policy
        engine's active temporal sessions. For more information about temporal policy sessions, see session-based
        temporal policies. The policy engine returns an HTTP 409 ConflictException to in-flight sessions. To resume, you
        must start a new session with a new session ID.

        Args:
            policy_engine_id: The identifier of the policy engine which contains this policy. Policy engines group
                related policies and provide the execution context for policy evaluation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyEnginesPoliciesRequest | PolicyEnginesPoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePolicyResponse],
            error_mapper=create_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_policy(
        self, policy_engine_id: str, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePolicyResponse, DeletePolicyErrorBody]:
        """Deletes an existing policy from the AgentCore Policy system. Once deleted, the policy can no longer be used
        for agent behavior control and all references to it become invalid. This is an asynchronous operation. Use the
        GetPolicy operation to poll the status field to track completion.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be deleted. This ensures
                the policy is deleted from the correct policy engine context.
            policy_id: The unique identifier of the policy to be deleted. This must be a valid policy ID that exists
                within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies/{policyId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id), param[str]("policyId", policy_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePolicyResponse],
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    async def get_policy(
        self, policy_engine_id: str, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyResponse, GetPolicyErrorBody]:
        """Retrieves detailed information about a specific policy within the AgentCore Policy system. This operation
        returns the complete policy definition, metadata, and current status, allowing administrators to review and
        manage policy configurations.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be retrieved.
            policy_id: The unique identifier of the policy to be retrieved. This must be a valid policy ID that exists
                within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies/{policyId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id), param[str]("policyId", policy_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyResponse],
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    async def list_policies(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        target_resource_scope: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPoliciesResponse, ListPoliciesErrorBody]:
        """Retrieves a list of policies within the AgentCore Policy engine. This operation supports pagination and
        filtering to help administrators manage and discover policies across policy engines. Results can be filtered by
        policy engine or resource associations.

        Args:
            policy_engine_id: The identifier of the policy engine whose policies to retrieve.
            next_token: A pagination token returned from a previous ListPolicies call. Use this token to retrieve the
                next page of results when the response is paginated.
            max_results: The maximum number of policies to return in a single response. If not specified, the default is
                10 policies per page, with a maximum of 100 per page.
            target_resource_scope: Optional filter to list policies that apply to a specific resource scope or resource
                type. This helps narrow down policy results to those relevant for particular Amazon Web Services
                resources, agent tools, or operational contexts within the policy engine ecosystem.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("targetResourceScope", target_resource_scope),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPoliciesResponse],
            error_mapper=list_policies_error_mapper,
            request_options=request_options,
        )

    async def update_policy(
        self,
        policy_engine_id: str,
        policy_id: str,
        *,
        body: PolicyEnginesPoliciesRequestUpdatePolicy | PolicyEnginesPoliciesRequestUpdatePolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePolicyResponse, UpdatePolicyErrorBody]:
        """Updates an existing policy within the AgentCore Policy system. This operation allows modification of the
        policy description and definition while maintaining the policy's identity. The updated policy is validated
        against the Cedar schema before being applied. This is an asynchronous operation. Use the GetPolicy operation to
        poll the status field to track completion. If the updated policy is a temporal policy, the policy engine
        invalidates all active temporal sessions. If the update adds or removes temporal operators, the policy engine
        also invalidates active temporal sessions. For more information about temporal policy sessions, see
        session-based temporal policies. The policy engine returns an HTTP 409 ConflictException to in-flight sessions.
        To resume, you must start a new session with a new session ID.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to be updated. This ensures
                the policy is updated within the correct policy engine context.
            policy_id: The unique identifier of the policy to be updated. This must be a valid policy ID that exists
                within the specified policy engine.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policies/{policyId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id), param[str]("policyId", policy_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PolicyEnginesPoliciesRequestUpdatePolicy | PolicyEnginesPoliciesRequestUpdatePolicyDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePolicyResponse],
            error_mapper=update_policy_error_mapper,
            request_options=request_options,
        )
