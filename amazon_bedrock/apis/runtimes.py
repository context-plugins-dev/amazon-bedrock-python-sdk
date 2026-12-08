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
from ..errors.create_agent_runtime_error import CreateAgentRuntimeErrorBody, create_agent_runtime_error_mapper
from ..errors.delete_agent_runtime_error import DeleteAgentRuntimeErrorBody, delete_agent_runtime_error_mapper
from ..errors.get_agent_runtime_error import GetAgentRuntimeErrorBody, get_agent_runtime_error_mapper
from ..errors.list_agent_runtimes_error import ListAgentRuntimesErrorBody, list_agent_runtimes_error_mapper
from ..errors.update_agent_runtime_error import UpdateAgentRuntimeErrorBody, update_agent_runtime_error_mapper
from ..models.create_agent_runtime_response import CreateAgentRuntimeResponse
from ..models.delete_agent_runtime_response import DeleteAgentRuntimeResponse
from ..models.get_agent_runtime_response import GetAgentRuntimeResponse
from ..models.list_agent_runtimes_response import ListAgentRuntimesResponse
from ..models.runtimes_request import RuntimesRequest, RuntimesRequestDict
from ..models.runtimes_request_update_agent_runtime import (
    RuntimesRequestUpdateAgentRuntime,
    RuntimesRequestUpdateAgentRuntimeDict,
)
from ..models.update_agent_runtime_response import UpdateAgentRuntimeResponse
from ..server.server import Server


class Runtimes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RuntimesWithRawResponse(client, server, auth)

    def create_agent_runtime(
        self,
        *,
        body: RuntimesRequest | RuntimesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAgentRuntimeResponse:
        """Creates an Amazon Bedrock AgentCore Runtime.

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
        return unwrap(self._with_raw_response.create_agent_runtime(body=body, request_options=request_options))

    def delete_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        version: str | None = None,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteAgentRuntimeResponse:
        """Deletes an Amazon Bedrock AgentCore Runtime, or a single version of an AgentCore Runtime when you provide the
        version qualifier.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to delete.
            version: The version of the AgentCore Runtime to delete. When you provide this value, only that version is
                deleted. When you omit it, the entire AgentCore Runtime and all of its versions are deleted.
            client_token: A unique, case-sensitive identifier to ensure that the operation completes no more than one
                time. If this token matches a previous request, the service ignores the request but does not return an
                error.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_agent_runtime(
                agent_runtime_id, version=version, client_token=client_token, request_options=request_options
            ),
        )

    def get_agent_runtime(
        self, agent_runtime_id: str, *, version: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetAgentRuntimeResponse:
        """Gets an Amazon Bedrock AgentCore Runtime.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to retrieve.
            version: The version of the AgentCore Runtime to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_runtime(
                agent_runtime_id, version=version, request_options=request_options
            ),
        )

    def list_agent_runtimes(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentRuntimesResponse:
        """Lists all Amazon Secure Agents in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_agent_runtimes(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        body: RuntimesRequestUpdateAgentRuntime | RuntimesRequestUpdateAgentRuntimeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAgentRuntimeResponse:
        """Updates an existing Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to update.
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
            self._with_raw_response.update_agent_runtime(agent_runtime_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RuntimesWithRawResponse:
        return self._with_raw_response


class AsyncRuntimes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRuntimesWithRawResponse(client, server, auth)

    async def create_agent_runtime(
        self,
        *,
        body: RuntimesRequest | RuntimesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAgentRuntimeResponse:
        """Creates an Amazon Bedrock AgentCore Runtime.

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
        return unwrap(await self._with_raw_response.create_agent_runtime(body=body, request_options=request_options))

    async def delete_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        version: str | None = None,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteAgentRuntimeResponse:
        """Deletes an Amazon Bedrock AgentCore Runtime, or a single version of an AgentCore Runtime when you provide the
        version qualifier.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to delete.
            version: The version of the AgentCore Runtime to delete. When you provide this value, only that version is
                deleted. When you omit it, the entire AgentCore Runtime and all of its versions are deleted.
            client_token: A unique, case-sensitive identifier to ensure that the operation completes no more than one
                time. If this token matches a previous request, the service ignores the request but does not return an
                error.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_agent_runtime(
                agent_runtime_id, version=version, client_token=client_token, request_options=request_options
            ),
        )

    async def get_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAgentRuntimeResponse:
        """Gets an Amazon Bedrock AgentCore Runtime.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to retrieve.
            version: The version of the AgentCore Runtime to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_runtime(
                agent_runtime_id, version=version, request_options=request_options
            ),
        )

    async def list_agent_runtimes(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentRuntimesResponse:
        """Lists all Amazon Secure Agents in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_agent_runtimes(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        body: RuntimesRequestUpdateAgentRuntime | RuntimesRequestUpdateAgentRuntimeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAgentRuntimeResponse:
        """Updates an existing Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to update.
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
            await self._with_raw_response.update_agent_runtime(
                agent_runtime_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRuntimesWithRawResponse:
        return self._with_raw_response


class RuntimesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_agent_runtime(
        self,
        *,
        body: RuntimesRequest | RuntimesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentRuntimeResponse, CreateAgentRuntimeErrorBody]:
        """Creates an Amazon Bedrock AgentCore Runtime.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuntimesRequest | RuntimesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAgentRuntimeResponse],
            error_mapper=create_agent_runtime_error_mapper,
            request_options=request_options,
        )

    def delete_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        version: str | None = None,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAgentRuntimeResponse, DeleteAgentRuntimeErrorBody]:
        """Deletes an Amazon Bedrock AgentCore Runtime, or a single version of an AgentCore Runtime when you provide the
        version qualifier.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to delete.
            version: The version of the AgentCore Runtime to delete. When you provide this value, only that version is
                deleted. When you omit it, the entire AgentCore Runtime and all of its versions are deleted.
            client_token: A unique, case-sensitive identifier to ensure that the operation completes no more than one
                time. If this token matches a previous request, the service ignores the request but does not return an
                error.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/{agentRuntimeId}/"),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            query_params=[param[str | None]("version", version), param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAgentRuntimeResponse],
            error_mapper=delete_agent_runtime_error_mapper,
            request_options=request_options,
        )

    def get_agent_runtime(
        self, agent_runtime_id: str, *, version: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentRuntimeResponse, GetAgentRuntimeErrorBody]:
        """Gets an Amazon Bedrock AgentCore Runtime.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to retrieve.
            version: The version of the AgentCore Runtime to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/{agentRuntimeId}/"),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            query_params=[param[str | None]("version", version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentRuntimeResponse],
            error_mapper=get_agent_runtime_error_mapper,
            request_options=request_options,
        )

    def list_agent_runtimes(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentRuntimesResponse, ListAgentRuntimesErrorBody]:
        """Lists all Amazon Secure Agents in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentRuntimesResponse],
            error_mapper=list_agent_runtimes_error_mapper,
            request_options=request_options,
        )

    def update_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        body: RuntimesRequestUpdateAgentRuntime | RuntimesRequestUpdateAgentRuntimeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentRuntimeResponse, UpdateAgentRuntimeErrorBody]:
        """Updates an existing Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/{agentRuntimeId}/"),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuntimesRequestUpdateAgentRuntime | RuntimesRequestUpdateAgentRuntimeDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAgentRuntimeResponse],
            error_mapper=update_agent_runtime_error_mapper,
            request_options=request_options,
        )


class AsyncRuntimesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_agent_runtime(
        self,
        *,
        body: RuntimesRequest | RuntimesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentRuntimeResponse, CreateAgentRuntimeErrorBody]:
        """Creates an Amazon Bedrock AgentCore Runtime.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuntimesRequest | RuntimesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAgentRuntimeResponse],
            error_mapper=create_agent_runtime_error_mapper,
            request_options=request_options,
        )

    async def delete_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        version: str | None = None,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAgentRuntimeResponse, DeleteAgentRuntimeErrorBody]:
        """Deletes an Amazon Bedrock AgentCore Runtime, or a single version of an AgentCore Runtime when you provide the
        version qualifier.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to delete.
            version: The version of the AgentCore Runtime to delete. When you provide this value, only that version is
                deleted. When you omit it, the entire AgentCore Runtime and all of its versions are deleted.
            client_token: A unique, case-sensitive identifier to ensure that the operation completes no more than one
                time. If this token matches a previous request, the service ignores the request but does not return an
                error.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/{agentRuntimeId}/"),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            query_params=[param[str | None]("version", version), param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAgentRuntimeResponse],
            error_mapper=delete_agent_runtime_error_mapper,
            request_options=request_options,
        )

    async def get_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentRuntimeResponse, GetAgentRuntimeErrorBody]:
        """Gets an Amazon Bedrock AgentCore Runtime.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to retrieve.
            version: The version of the AgentCore Runtime to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/{agentRuntimeId}/"),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            query_params=[param[str | None]("version", version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentRuntimeResponse],
            error_mapper=get_agent_runtime_error_mapper,
            request_options=request_options,
        )

    async def list_agent_runtimes(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentRuntimesResponse, ListAgentRuntimesErrorBody]:
        """Lists all Amazon Secure Agents in your account.

        Args:
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentRuntimesResponse],
            error_mapper=list_agent_runtimes_error_mapper,
            request_options=request_options,
        )

    async def update_agent_runtime(
        self,
        agent_runtime_id: str,
        *,
        body: RuntimesRequestUpdateAgentRuntime | RuntimesRequestUpdateAgentRuntimeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentRuntimeResponse, UpdateAgentRuntimeErrorBody]:
        """Updates an existing Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/runtimes/{agentRuntimeId}/"),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuntimesRequestUpdateAgentRuntime | RuntimesRequestUpdateAgentRuntimeDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAgentRuntimeResponse],
            error_mapper=update_agent_runtime_error_mapper,
            request_options=request_options,
        )
