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
from ..errors.create_policy_engine_error import CreatePolicyEngineErrorBody, create_policy_engine_error_mapper
from ..errors.delete_policy_engine_error import DeletePolicyEngineErrorBody, delete_policy_engine_error_mapper
from ..errors.get_policy_engine_error import GetPolicyEngineErrorBody, get_policy_engine_error_mapper
from ..errors.list_policy_engines_error import ListPolicyEnginesErrorBody, list_policy_engines_error_mapper
from ..errors.update_policy_engine_error import UpdatePolicyEngineErrorBody, update_policy_engine_error_mapper
from ..models.create_policy_engine_response import CreatePolicyEngineResponse
from ..models.delete_policy_engine_response import DeletePolicyEngineResponse
from ..models.get_policy_engine_response import GetPolicyEngineResponse
from ..models.list_policy_engines_response import ListPolicyEnginesResponse
from ..models.policy_engines_request import PolicyEnginesRequest, PolicyEnginesRequestDict
from ..models.policy_engines_request_update_policy_engine import (
    PolicyEnginesRequestUpdatePolicyEngine,
    PolicyEnginesRequestUpdatePolicyEngineDict,
)
from ..models.update_policy_engine_response import UpdatePolicyEngineResponse
from ..server.server import Server


class PolicyEngines:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyEnginesWithRawResponse(client, server, auth)

    def create_policy_engine(
        self,
        *,
        body: PolicyEnginesRequest | PolicyEnginesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePolicyEngineResponse:
        """Creates a new policy engine within the AgentCore Policy system. A policy engine is a collection of policies
        that evaluates and authorizes agent tool calls. When associated with Gateways (each Gateway can be associated
        with at most one policy engine, but multiple Gateways can be associated with the same engine), the policy engine
        intercepts all agent requests and determines whether to allow or deny each action based on the defined policies.
        This is an asynchronous operation. Use the GetPolicyEngine operation to poll the status field to track
        completion.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_policy_engine(body=body, request_options=request_options))

    def delete_policy_engine(
        self, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeletePolicyEngineResponse:
        """Deletes an existing policy engine from the AgentCore Policy system. The policy engine must not have any
        associated policies before deletion. Once deleted, the policy engine and all its configurations become
        unavailable for policy management and evaluation. This is an asynchronous operation. Use the GetPolicyEngine
        operation to poll the status field to track completion.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be deleted. This must be a valid policy
                engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_policy_engine(policy_engine_id, request_options=request_options))

    def get_policy_engine(
        self, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicyEngineResponse:
        """Retrieves detailed information about a specific policy engine within the AgentCore Policy system. This
        operation returns the complete policy engine configuration, metadata, and current status, allowing
        administrators to review and manage policy engine settings.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be retrieved. This must be a valid policy
                engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_policy_engine(policy_engine_id, request_options=request_options))

    def list_policy_engines(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyEnginesResponse:
        """Retrieves a list of policy engines within the AgentCore Policy system. This operation supports pagination to
        help administrators discover and manage policy engines across their account. Each policy engine serves as a
        container for related policies.

        Args:
            next_token: A pagination token returned from a previous ListPolicyEngines call. Use this token to retrieve
                the next page of results when the response is paginated.
            max_results: The maximum number of policy engines to return in a single response. If not specified, the
                default is 10 policy engines per page, with a maximum of 100 per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_policy_engines(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_policy_engine(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesRequestUpdatePolicyEngine | PolicyEnginesRequestUpdatePolicyEngineDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePolicyEngineResponse:
        """Updates an existing policy engine within the AgentCore Policy system. This operation allows modification of
        the policy engine description while maintaining its identity. This is an asynchronous operation. Use the
        GetPolicyEngine operation to poll the status field to track completion.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be updated.
            body: The request body.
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
            self._with_raw_response.update_policy_engine(policy_engine_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PolicyEnginesWithRawResponse:
        return self._with_raw_response


class AsyncPolicyEngines:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyEnginesWithRawResponse(client, server, auth)

    async def create_policy_engine(
        self,
        *,
        body: PolicyEnginesRequest | PolicyEnginesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePolicyEngineResponse:
        """Creates a new policy engine within the AgentCore Policy system. A policy engine is a collection of policies
        that evaluates and authorizes agent tool calls. When associated with Gateways (each Gateway can be associated
        with at most one policy engine, but multiple Gateways can be associated with the same engine), the policy engine
        intercepts all agent requests and determines whether to allow or deny each action based on the defined policies.
        This is an asynchronous operation. Use the GetPolicyEngine operation to poll the status field to track
        completion.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_policy_engine(body=body, request_options=request_options))

    async def delete_policy_engine(
        self, policy_engine_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeletePolicyEngineResponse:
        """Deletes an existing policy engine from the AgentCore Policy system. The policy engine must not have any
        associated policies before deletion. Once deleted, the policy engine and all its configurations become
        unavailable for policy management and evaluation. This is an asynchronous operation. Use the GetPolicyEngine
        operation to poll the status field to track completion.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be deleted. This must be a valid policy
                engine ID that exists within the account.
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
            await self._with_raw_response.delete_policy_engine(policy_engine_id, request_options=request_options)
        )

    async def get_policy_engine(
        self, policy_engine_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicyEngineResponse:
        """Retrieves detailed information about a specific policy engine within the AgentCore Policy system. This
        operation returns the complete policy engine configuration, metadata, and current status, allowing
        administrators to review and manage policy engine settings.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be retrieved. This must be a valid policy
                engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_policy_engine(policy_engine_id, request_options=request_options)
        )

    async def list_policy_engines(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyEnginesResponse:
        """Retrieves a list of policy engines within the AgentCore Policy system. This operation supports pagination to
        help administrators discover and manage policy engines across their account. Each policy engine serves as a
        container for related policies.

        Args:
            next_token: A pagination token returned from a previous ListPolicyEngines call. Use this token to retrieve
                the next page of results when the response is paginated.
            max_results: The maximum number of policy engines to return in a single response. If not specified, the
                default is 10 policy engines per page, with a maximum of 100 per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_policy_engines(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_policy_engine(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesRequestUpdatePolicyEngine | PolicyEnginesRequestUpdatePolicyEngineDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePolicyEngineResponse:
        """Updates an existing policy engine within the AgentCore Policy system. This operation allows modification of
        the policy engine description while maintaining its identity. This is an asynchronous operation. Use the
        GetPolicyEngine operation to poll the status field to track completion.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be updated.
            body: The request body.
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
            await self._with_raw_response.update_policy_engine(
                policy_engine_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPolicyEnginesWithRawResponse:
        return self._with_raw_response


class PolicyEnginesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_policy_engine(
        self,
        *,
        body: PolicyEnginesRequest | PolicyEnginesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyEngineResponse, CreatePolicyEngineErrorBody]:
        """Creates a new policy engine within the AgentCore Policy system. A policy engine is a collection of policies
        that evaluates and authorizes agent tool calls. When associated with Gateways (each Gateway can be associated
        with at most one policy engine, but multiple Gateways can be associated with the same engine), the policy engine
        intercepts all agent requests and determines whether to allow or deny each action based on the defined policies.
        This is an asynchronous operation. Use the GetPolicyEngine operation to poll the status field to track
        completion.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyEnginesRequest | PolicyEnginesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePolicyEngineResponse],
            error_mapper=create_policy_engine_error_mapper,
            request_options=request_options,
        )

    def delete_policy_engine(
        self, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePolicyEngineResponse, DeletePolicyEngineErrorBody]:
        """Deletes an existing policy engine from the AgentCore Policy system. The policy engine must not have any
        associated policies before deletion. Once deleted, the policy engine and all its configurations become
        unavailable for policy management and evaluation. This is an asynchronous operation. Use the GetPolicyEngine
        operation to poll the status field to track completion.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be deleted. This must be a valid policy
                engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines/{policyEngineId}"),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePolicyEngineResponse],
            error_mapper=delete_policy_engine_error_mapper,
            request_options=request_options,
        )

    def get_policy_engine(
        self, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyEngineResponse, GetPolicyEngineErrorBody]:
        """Retrieves detailed information about a specific policy engine within the AgentCore Policy system. This
        operation returns the complete policy engine configuration, metadata, and current status, allowing
        administrators to review and manage policy engine settings.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be retrieved. This must be a valid policy
                engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines/{policyEngineId}"),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyEngineResponse],
            error_mapper=get_policy_engine_error_mapper,
            request_options=request_options,
        )

    def list_policy_engines(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyEnginesResponse, ListPolicyEnginesErrorBody]:
        """Retrieves a list of policy engines within the AgentCore Policy system. This operation supports pagination to
        help administrators discover and manage policy engines across their account. Each policy engine serves as a
        container for related policies.

        Args:
            next_token: A pagination token returned from a previous ListPolicyEngines call. Use this token to retrieve
                the next page of results when the response is paginated.
            max_results: The maximum number of policy engines to return in a single response. If not specified, the
                default is 10 policy engines per page, with a maximum of 100 per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyEnginesResponse],
            error_mapper=list_policy_engines_error_mapper,
            request_options=request_options,
        )

    def update_policy_engine(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesRequestUpdatePolicyEngine | PolicyEnginesRequestUpdatePolicyEngineDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePolicyEngineResponse, UpdatePolicyEngineErrorBody]:
        """Updates an existing policy engine within the AgentCore Policy system. This operation allows modification of
        the policy engine description while maintaining its identity. This is an asynchronous operation. Use the
        GetPolicyEngine operation to poll the status field to track completion.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines/{policyEngineId}"),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyEnginesRequestUpdatePolicyEngine | PolicyEnginesRequestUpdatePolicyEngineDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePolicyEngineResponse],
            error_mapper=update_policy_engine_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyEnginesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_policy_engine(
        self,
        *,
        body: PolicyEnginesRequest | PolicyEnginesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePolicyEngineResponse, CreatePolicyEngineErrorBody]:
        """Creates a new policy engine within the AgentCore Policy system. A policy engine is a collection of policies
        that evaluates and authorizes agent tool calls. When associated with Gateways (each Gateway can be associated
        with at most one policy engine, but multiple Gateways can be associated with the same engine), the policy engine
        intercepts all agent requests and determines whether to allow or deny each action based on the defined policies.
        This is an asynchronous operation. Use the GetPolicyEngine operation to poll the status field to track
        completion.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyEnginesRequest | PolicyEnginesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePolicyEngineResponse],
            error_mapper=create_policy_engine_error_mapper,
            request_options=request_options,
        )

    async def delete_policy_engine(
        self, policy_engine_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePolicyEngineResponse, DeletePolicyEngineErrorBody]:
        """Deletes an existing policy engine from the AgentCore Policy system. The policy engine must not have any
        associated policies before deletion. Once deleted, the policy engine and all its configurations become
        unavailable for policy management and evaluation. This is an asynchronous operation. Use the GetPolicyEngine
        operation to poll the status field to track completion.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be deleted. This must be a valid policy
                engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines/{policyEngineId}"),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePolicyEngineResponse],
            error_mapper=delete_policy_engine_error_mapper,
            request_options=request_options,
        )

    async def get_policy_engine(
        self, policy_engine_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyEngineResponse, GetPolicyEngineErrorBody]:
        """Retrieves detailed information about a specific policy engine within the AgentCore Policy system. This
        operation returns the complete policy engine configuration, metadata, and current status, allowing
        administrators to review and manage policy engine settings.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be retrieved. This must be a valid policy
                engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines/{policyEngineId}"),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyEngineResponse],
            error_mapper=get_policy_engine_error_mapper,
            request_options=request_options,
        )

    async def list_policy_engines(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyEnginesResponse, ListPolicyEnginesErrorBody]:
        """Retrieves a list of policy engines within the AgentCore Policy system. This operation supports pagination to
        help administrators discover and manage policy engines across their account. Each policy engine serves as a
        container for related policies.

        Args:
            next_token: A pagination token returned from a previous ListPolicyEngines call. Use this token to retrieve
                the next page of results when the response is paginated.
            max_results: The maximum number of policy engines to return in a single response. If not specified, the
                default is 10 policy engines per page, with a maximum of 100 per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyEnginesResponse],
            error_mapper=list_policy_engines_error_mapper,
            request_options=request_options,
        )

    async def update_policy_engine(
        self,
        policy_engine_id: str,
        *,
        body: PolicyEnginesRequestUpdatePolicyEngine | PolicyEnginesRequestUpdatePolicyEngineDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePolicyEngineResponse, UpdatePolicyEngineErrorBody]:
        """Updates an existing policy engine within the AgentCore Policy system. This operation allows modification of
        the policy engine description while maintaining its identity. This is an asynchronous operation. Use the
        GetPolicyEngine operation to poll the status field to track completion.

        Args:
            policy_engine_id: The unique identifier of the policy engine to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engines/{policyEngineId}"),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PolicyEnginesRequestUpdatePolicyEngine | PolicyEnginesRequestUpdatePolicyEngineDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePolicyEngineResponse],
            error_mapper=update_policy_engine_error_mapper,
            request_options=request_options,
        )
