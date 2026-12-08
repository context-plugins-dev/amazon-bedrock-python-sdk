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
from ..errors.delete_model_invocation_logging_configuration_error import (
    DeleteModelInvocationLoggingConfigurationErrorBody,
    delete_model_invocation_logging_configuration_error_mapper,
)
from ..errors.get_model_invocation_logging_configuration_error import (
    GetModelInvocationLoggingConfigurationErrorBody,
    get_model_invocation_logging_configuration_error_mapper,
)
from ..errors.put_model_invocation_logging_configuration_error import (
    PutModelInvocationLoggingConfigurationErrorBody,
    put_model_invocation_logging_configuration_error_mapper,
)
from ..models.get_model_invocation_logging_configuration_response import GetModelInvocationLoggingConfigurationResponse
from ..models.logging_modelinvocations_request import LoggingModelinvocationsRequest, LoggingModelinvocationsRequestDict
from ..server.server import Server


class Logging:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LoggingWithRawResponse(client, server, auth)

    def delete_model_invocation_logging_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete the invocation logging.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_model_invocation_logging_configuration(request_options=request_options)
        )

    def get_model_invocation_logging_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetModelInvocationLoggingConfigurationResponse:
        """Get the current configuration values for model invocation logging.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_model_invocation_logging_configuration(request_options=request_options)
        )

    def put_model_invocation_logging_configuration(
        self,
        *,
        body: LoggingModelinvocationsRequest | LoggingModelinvocationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Set the configuration values for model invocation logging.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_model_invocation_logging_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LoggingWithRawResponse:
        return self._with_raw_response


class AsyncLogging:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLoggingWithRawResponse(client, server, auth)

    async def delete_model_invocation_logging_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete the invocation logging.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_model_invocation_logging_configuration(request_options=request_options)
        )

    async def get_model_invocation_logging_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetModelInvocationLoggingConfigurationResponse:
        """Get the current configuration values for model invocation logging.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_model_invocation_logging_configuration(request_options=request_options)
        )

    async def put_model_invocation_logging_configuration(
        self,
        *,
        body: LoggingModelinvocationsRequest | LoggingModelinvocationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Set the configuration values for model invocation logging.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_model_invocation_logging_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLoggingWithRawResponse:
        return self._with_raw_response


class LoggingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_model_invocation_logging_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteModelInvocationLoggingConfigurationErrorBody]:
        """Delete the invocation logging.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/logging/modelinvocations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_model_invocation_logging_configuration_error_mapper,
            request_options=request_options,
        )

    def get_model_invocation_logging_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelInvocationLoggingConfigurationResponse, GetModelInvocationLoggingConfigurationErrorBody]:
        """Get the current configuration values for model invocation logging.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/logging/modelinvocations"
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetModelInvocationLoggingConfigurationResponse],
            error_mapper=get_model_invocation_logging_configuration_error_mapper,
            request_options=request_options,
        )

    def put_model_invocation_logging_configuration(
        self,
        *,
        body: LoggingModelinvocationsRequest | LoggingModelinvocationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutModelInvocationLoggingConfigurationErrorBody]:
        """Set the configuration values for model invocation logging.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/logging/modelinvocations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LoggingModelinvocationsRequest | LoggingModelinvocationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_model_invocation_logging_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncLoggingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_model_invocation_logging_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteModelInvocationLoggingConfigurationErrorBody]:
        """Delete the invocation logging.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/logging/modelinvocations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_model_invocation_logging_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_model_invocation_logging_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelInvocationLoggingConfigurationResponse, GetModelInvocationLoggingConfigurationErrorBody]:
        """Get the current configuration values for model invocation logging.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/logging/modelinvocations"
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetModelInvocationLoggingConfigurationResponse],
            error_mapper=get_model_invocation_logging_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_model_invocation_logging_configuration(
        self,
        *,
        body: LoggingModelinvocationsRequest | LoggingModelinvocationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutModelInvocationLoggingConfigurationErrorBody]:
        """Set the configuration values for model invocation logging.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/logging/modelinvocations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LoggingModelinvocationsRequest | LoggingModelinvocationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_model_invocation_logging_configuration_error_mapper,
            request_options=request_options,
        )
