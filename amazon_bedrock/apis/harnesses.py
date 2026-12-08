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
from ..errors.create_harness_error import CreateHarnessErrorBody, create_harness_error_mapper
from ..errors.delete_harness_error import DeleteHarnessErrorBody, delete_harness_error_mapper
from ..errors.get_harness_error import GetHarnessErrorBody, get_harness_error_mapper
from ..errors.invoke_harness_error import InvokeHarnessErrorBody, invoke_harness_error_mapper
from ..errors.list_harnesses_error import ListHarnessesErrorBody, list_harnesses_error_mapper
from ..errors.update_harness_error import UpdateHarnessErrorBody, update_harness_error_mapper
from ..models.create_harness_response import CreateHarnessResponse
from ..models.delete_harness_response import DeleteHarnessResponse
from ..models.get_harness_response import GetHarnessResponse
from ..models.harnesses_invoke_request import HarnessesInvokeRequest, HarnessesInvokeRequestDict
from ..models.harnesses_request import HarnessesRequest, HarnessesRequestDict
from ..models.harnesses_request_update_harness import HarnessesRequestUpdateHarness, HarnessesRequestUpdateHarnessDict
from ..models.invoke_harness_response import InvokeHarnessResponse
from ..models.list_harnesses_response import ListHarnessesResponse
from ..models.update_harness_response import UpdateHarnessResponse
from ..server.server import Server


class Harnesses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HarnessesWithRawResponse(client, server, auth)

    def create_harness(
        self,
        *,
        body: HarnessesRequest | HarnessesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateHarnessResponse:
        """Operation to create a harness.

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
        return unwrap(self._with_raw_response.create_harness(body=body, request_options=request_options))

    def delete_harness(
        self,
        harness_id: str,
        *,
        client_token: str | None = None,
        delete_managed_memory: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteHarnessResponse:
        """Operation to delete a Harness.

        Args:
            harness_id: The ID of the harness to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            delete_managed_memory: Whether to delete the managed memory on harness deletion. Default: true. If false,
                the memory is disassociated and becomes a regular customer-owned resource.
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
            self._with_raw_response.delete_harness(
                harness_id,
                client_token=client_token,
                delete_managed_memory=delete_managed_memory,
                request_options=request_options,
            ),
        )

    def get_harness(
        self,
        harness_id: str,
        *,
        harness_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetHarnessResponse:
        """Operation to get a single harness.

        Args:
            harness_id: The ID of the harness to retrieve.
            harness_version: Specific version of the harness to retrieve. If omitted, returns the current Harness
                configuration, including its status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_harness(
                harness_id, harness_version=harness_version, request_options=request_options
            ),
        )

    def invoke_harness(
        self,
        harness_arn: str,
        x_amzn_bedrock_agent_core_runtime_session_id: str,
        *,
        qualifier: str | None = None,
        x_amzn_bedrock_agent_core_runtime_user_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        x_amzn_trace_id: str | None = None,
        baggage: str | None = None,
        body: HarnessesInvokeRequest | HarnessesInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeHarnessResponse:
        """Operation to invoke a Harness.

        Args:
            harness_arn: The ARN of the harness to invoke.
            x_amzn_bedrock_agent_core_runtime_session_id: The session ID for the invocation. Use the same session ID
                across requests to continue a conversation.
            qualifier: The endpoint name to invoke. If omitted, the DEFAULT endpoint is used.
            x_amzn_bedrock_agent_core_runtime_user_id: An identifier for the end user making the request. This value is
                passed through to the runtime container.
            traceparent: W3C trace context parent header containing version, trace ID, parent span ID, and trace flags.
            tracestate: W3C trace context state header for vendor-specific trace information.
            x_amzn_trace_id: Trace ID for maintaining observability through the operation.
            baggage: W3C Baggage header for user-defined context propagation. Format: key1=value1,key2=value2
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException RuntimeClientError
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RuntimeClientError | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.invoke_harness(
                harness_arn,
                x_amzn_bedrock_agent_core_runtime_session_id,
                qualifier=qualifier,
                x_amzn_bedrock_agent_core_runtime_user_id=x_amzn_bedrock_agent_core_runtime_user_id,
                traceparent=traceparent,
                tracestate=tracestate,
                x_amzn_trace_id=x_amzn_trace_id,
                baggage=baggage,
                body=body,
                request_options=request_options,
            ),
        )

    def list_harnesses(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListHarnessesResponse:
        """Operation to list harnesses.

        Args:
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_harnesses(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_harness(
        self,
        harness_id: str,
        *,
        body: HarnessesRequestUpdateHarness | HarnessesRequestUpdateHarnessDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateHarnessResponse:
        """Operation to update a harness.

        Args:
            harness_id: The ID of the harness to update.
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
        return unwrap(self._with_raw_response.update_harness(harness_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> HarnessesWithRawResponse:
        return self._with_raw_response


class AsyncHarnesses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHarnessesWithRawResponse(client, server, auth)

    async def create_harness(
        self,
        *,
        body: HarnessesRequest | HarnessesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateHarnessResponse:
        """Operation to create a harness.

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
        return unwrap(await self._with_raw_response.create_harness(body=body, request_options=request_options))

    async def delete_harness(
        self,
        harness_id: str,
        *,
        client_token: str | None = None,
        delete_managed_memory: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteHarnessResponse:
        """Operation to delete a Harness.

        Args:
            harness_id: The ID of the harness to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            delete_managed_memory: Whether to delete the managed memory on harness deletion. Default: true. If false,
                the memory is disassociated and becomes a regular customer-owned resource.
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
            await self._with_raw_response.delete_harness(
                harness_id,
                client_token=client_token,
                delete_managed_memory=delete_managed_memory,
                request_options=request_options,
            ),
        )

    async def get_harness(
        self,
        harness_id: str,
        *,
        harness_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetHarnessResponse:
        """Operation to get a single harness.

        Args:
            harness_id: The ID of the harness to retrieve.
            harness_version: Specific version of the harness to retrieve. If omitted, returns the current Harness
                configuration, including its status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_harness(
                harness_id, harness_version=harness_version, request_options=request_options
            ),
        )

    async def invoke_harness(
        self,
        harness_arn: str,
        x_amzn_bedrock_agent_core_runtime_session_id: str,
        *,
        qualifier: str | None = None,
        x_amzn_bedrock_agent_core_runtime_user_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        x_amzn_trace_id: str | None = None,
        baggage: str | None = None,
        body: HarnessesInvokeRequest | HarnessesInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeHarnessResponse:
        """Operation to invoke a Harness.

        Args:
            harness_arn: The ARN of the harness to invoke.
            x_amzn_bedrock_agent_core_runtime_session_id: The session ID for the invocation. Use the same session ID
                across requests to continue a conversation.
            qualifier: The endpoint name to invoke. If omitted, the DEFAULT endpoint is used.
            x_amzn_bedrock_agent_core_runtime_user_id: An identifier for the end user making the request. This value is
                passed through to the runtime container.
            traceparent: W3C trace context parent header containing version, trace ID, parent span ID, and trace flags.
            tracestate: W3C trace context state header for vendor-specific trace information.
            x_amzn_trace_id: Trace ID for maintaining observability through the operation.
            baggage: W3C Baggage header for user-defined context propagation. Format: key1=value1,key2=value2
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException RuntimeClientError
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RuntimeClientError | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_harness(
                harness_arn,
                x_amzn_bedrock_agent_core_runtime_session_id,
                qualifier=qualifier,
                x_amzn_bedrock_agent_core_runtime_user_id=x_amzn_bedrock_agent_core_runtime_user_id,
                traceparent=traceparent,
                tracestate=tracestate,
                x_amzn_trace_id=x_amzn_trace_id,
                baggage=baggage,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_harnesses(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListHarnessesResponse:
        """Operation to list harnesses.

        Args:
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_harnesses(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_harness(
        self,
        harness_id: str,
        *,
        body: HarnessesRequestUpdateHarness | HarnessesRequestUpdateHarnessDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateHarnessResponse:
        """Operation to update a harness.

        Args:
            harness_id: The ID of the harness to update.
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
            await self._with_raw_response.update_harness(harness_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncHarnessesWithRawResponse:
        return self._with_raw_response


class HarnessesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_harness(
        self,
        *,
        body: HarnessesRequest | HarnessesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateHarnessResponse, CreateHarnessErrorBody]:
        """Operation to create a harness.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HarnessesRequest | HarnessesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateHarnessResponse],
            error_mapper=create_harness_error_mapper,
            request_options=request_options,
        )

    def delete_harness(
        self,
        harness_id: str,
        *,
        client_token: str | None = None,
        delete_managed_memory: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteHarnessResponse, DeleteHarnessErrorBody]:
        """Operation to delete a Harness.

        Args:
            harness_id: The ID of the harness to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            delete_managed_memory: Whether to delete the managed memory on harness deletion. Default: true. If false,
                the memory is disassociated and becomes a regular customer-owned resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}"),
            path_params=[param[str]("harnessId", harness_id)],
            query_params=[
                param[str | None]("clientToken", client_token),
                param[bool | None]("deleteManagedMemory", delete_managed_memory),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteHarnessResponse],
            error_mapper=delete_harness_error_mapper,
            request_options=request_options,
        )

    def get_harness(
        self,
        harness_id: str,
        *,
        harness_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetHarnessResponse, GetHarnessErrorBody]:
        """Operation to get a single harness.

        Args:
            harness_id: The ID of the harness to retrieve.
            harness_version: Specific version of the harness to retrieve. If omitted, returns the current Harness
                configuration, including its status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}"),
            path_params=[param[str]("harnessId", harness_id)],
            query_params=[param[str | None]("harnessVersion", harness_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetHarnessResponse],
            error_mapper=get_harness_error_mapper,
            request_options=request_options,
        )

    def invoke_harness(
        self,
        harness_arn: str,
        x_amzn_bedrock_agent_core_runtime_session_id: str,
        *,
        qualifier: str | None = None,
        x_amzn_bedrock_agent_core_runtime_user_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        x_amzn_trace_id: str | None = None,
        baggage: str | None = None,
        body: HarnessesInvokeRequest | HarnessesInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeHarnessResponse, InvokeHarnessErrorBody]:
        """Operation to invoke a Harness.

        Args:
            harness_arn: The ARN of the harness to invoke.
            x_amzn_bedrock_agent_core_runtime_session_id: The session ID for the invocation. Use the same session ID
                across requests to continue a conversation.
            qualifier: The endpoint name to invoke. If omitted, the DEFAULT endpoint is used.
            x_amzn_bedrock_agent_core_runtime_user_id: An identifier for the end user making the request. This value is
                passed through to the runtime container.
            traceparent: W3C trace context parent header containing version, trace ID, parent span ID, and trace flags.
            tracestate: W3C trace context state header for vendor-specific trace information.
            x_amzn_trace_id: Trace ID for maintaining observability through the operation.
            baggage: W3C Baggage header for user-defined context propagation. Format: key1=value1,key2=value2
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/harnesses/invoke"),
            query_params=[param[str]("harnessArn", harness_arn), param[str | None]("qualifier", qualifier)],
            headers=[
                param[str]("X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-User-Id", x_amzn_bedrock_agent_core_runtime_user_id
                ),
                param[str | None]("traceparent", traceparent),
                param[str | None]("tracestate", tracestate),
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("baggage", baggage),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[HarnessesInvokeRequest | HarnessesInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeHarnessResponse],
            error_mapper=invoke_harness_error_mapper,
            request_options=request_options,
        )

    def list_harnesses(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHarnessesResponse, ListHarnessesErrorBody]:
        """Operation to list harnesses.

        Args:
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListHarnessesResponse],
            error_mapper=list_harnesses_error_mapper,
            request_options=request_options,
        )

    def update_harness(
        self,
        harness_id: str,
        *,
        body: HarnessesRequestUpdateHarness | HarnessesRequestUpdateHarnessDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateHarnessResponse, UpdateHarnessErrorBody]:
        """Operation to update a harness.

        Args:
            harness_id: The ID of the harness to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}"),
            path_params=[param[str]("harnessId", harness_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HarnessesRequestUpdateHarness | HarnessesRequestUpdateHarnessDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateHarnessResponse],
            error_mapper=update_harness_error_mapper,
            request_options=request_options,
        )


class AsyncHarnessesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_harness(
        self,
        *,
        body: HarnessesRequest | HarnessesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateHarnessResponse, CreateHarnessErrorBody]:
        """Operation to create a harness.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HarnessesRequest | HarnessesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateHarnessResponse],
            error_mapper=create_harness_error_mapper,
            request_options=request_options,
        )

    async def delete_harness(
        self,
        harness_id: str,
        *,
        client_token: str | None = None,
        delete_managed_memory: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteHarnessResponse, DeleteHarnessErrorBody]:
        """Operation to delete a Harness.

        Args:
            harness_id: The ID of the harness to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            delete_managed_memory: Whether to delete the managed memory on harness deletion. Default: true. If false,
                the memory is disassociated and becomes a regular customer-owned resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}"),
            path_params=[param[str]("harnessId", harness_id)],
            query_params=[
                param[str | None]("clientToken", client_token),
                param[bool | None]("deleteManagedMemory", delete_managed_memory),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteHarnessResponse],
            error_mapper=delete_harness_error_mapper,
            request_options=request_options,
        )

    async def get_harness(
        self,
        harness_id: str,
        *,
        harness_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetHarnessResponse, GetHarnessErrorBody]:
        """Operation to get a single harness.

        Args:
            harness_id: The ID of the harness to retrieve.
            harness_version: Specific version of the harness to retrieve. If omitted, returns the current Harness
                configuration, including its status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}"),
            path_params=[param[str]("harnessId", harness_id)],
            query_params=[param[str | None]("harnessVersion", harness_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetHarnessResponse],
            error_mapper=get_harness_error_mapper,
            request_options=request_options,
        )

    async def invoke_harness(
        self,
        harness_arn: str,
        x_amzn_bedrock_agent_core_runtime_session_id: str,
        *,
        qualifier: str | None = None,
        x_amzn_bedrock_agent_core_runtime_user_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        x_amzn_trace_id: str | None = None,
        baggage: str | None = None,
        body: HarnessesInvokeRequest | HarnessesInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeHarnessResponse, InvokeHarnessErrorBody]:
        """Operation to invoke a Harness.

        Args:
            harness_arn: The ARN of the harness to invoke.
            x_amzn_bedrock_agent_core_runtime_session_id: The session ID for the invocation. Use the same session ID
                across requests to continue a conversation.
            qualifier: The endpoint name to invoke. If omitted, the DEFAULT endpoint is used.
            x_amzn_bedrock_agent_core_runtime_user_id: An identifier for the end user making the request. This value is
                passed through to the runtime container.
            traceparent: W3C trace context parent header containing version, trace ID, parent span ID, and trace flags.
            tracestate: W3C trace context state header for vendor-specific trace information.
            x_amzn_trace_id: Trace ID for maintaining observability through the operation.
            baggage: W3C Baggage header for user-defined context propagation. Format: key1=value1,key2=value2
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/harnesses/invoke"),
            query_params=[param[str]("harnessArn", harness_arn), param[str | None]("qualifier", qualifier)],
            headers=[
                param[str]("X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-User-Id", x_amzn_bedrock_agent_core_runtime_user_id
                ),
                param[str | None]("traceparent", traceparent),
                param[str | None]("tracestate", tracestate),
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("baggage", baggage),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[HarnessesInvokeRequest | HarnessesInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeHarnessResponse],
            error_mapper=invoke_harness_error_mapper,
            request_options=request_options,
        )

    async def list_harnesses(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHarnessesResponse, ListHarnessesErrorBody]:
        """Operation to list harnesses.

        Args:
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListHarnessesResponse],
            error_mapper=list_harnesses_error_mapper,
            request_options=request_options,
        )

    async def update_harness(
        self,
        harness_id: str,
        *,
        body: HarnessesRequestUpdateHarness | HarnessesRequestUpdateHarnessDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateHarnessResponse, UpdateHarnessErrorBody]:
        """Operation to update a harness.

        Args:
            harness_id: The ID of the harness to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}"),
            path_params=[param[str]("harnessId", harness_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HarnessesRequestUpdateHarness | HarnessesRequestUpdateHarnessDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateHarnessResponse],
            error_mapper=update_harness_error_mapper,
            request_options=request_options,
        )
