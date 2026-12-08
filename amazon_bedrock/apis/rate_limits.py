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
from ..errors.batch_put_gateway_rate_limits_error import (
    BatchPutGatewayRateLimitsErrorBody,
    batch_put_gateway_rate_limits_error_mapper,
)
from ..errors.create_gateway_rate_limit_error import (
    CreateGatewayRateLimitErrorBody,
    create_gateway_rate_limit_error_mapper,
)
from ..errors.delete_gateway_rate_limit_error import (
    DeleteGatewayRateLimitErrorBody,
    delete_gateway_rate_limit_error_mapper,
)
from ..errors.get_gateway_rate_limit_error import GetGatewayRateLimitErrorBody, get_gateway_rate_limit_error_mapper
from ..errors.list_gateway_rate_limits_error import (
    ListGatewayRateLimitsErrorBody,
    list_gateway_rate_limits_error_mapper,
)
from ..errors.update_gateway_rate_limit_error import (
    UpdateGatewayRateLimitErrorBody,
    update_gateway_rate_limit_error_mapper,
)
from ..models.batch_put_gateway_rate_limits_response import BatchPutGatewayRateLimitsResponse
from ..models.create_gateway_rate_limit_response import CreateGatewayRateLimitResponse
from ..models.delete_gateway_rate_limit_response import DeleteGatewayRateLimitResponse
from ..models.gateways_rate_limits_batch_request import (
    GatewaysRateLimitsBatchRequest,
    GatewaysRateLimitsBatchRequestDict,
)
from ..models.gateways_rate_limits_request import GatewaysRateLimitsRequest, GatewaysRateLimitsRequestDict
from ..models.gateways_rate_limits_request_update_gateway_rate_limit import (
    GatewaysRateLimitsRequestUpdateGatewayRateLimit,
    GatewaysRateLimitsRequestUpdateGatewayRateLimitDict,
)
from ..models.get_gateway_rate_limit_response import GetGatewayRateLimitResponse
from ..models.list_gateway_rate_limits_response import ListGatewayRateLimitsResponse
from ..models.update_gateway_rate_limit_response import UpdateGatewayRateLimitResponse
from ..server.server import Server


class RateLimits:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RateLimitsWithRawResponse(client, server, auth)

    def batch_put_gateway_rate_limits(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRateLimitsBatchRequest | GatewaysRateLimitsBatchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchPutGatewayRateLimitsResponse:
        """Atomically creates or updates multiple rate limits for a gateway. The operation updates existing limits with
        matching keys and creates new limits for new keys. If the operation fails, the service applies no changes. Retry
        the request after resolving the issue.

        Args:
            gateway_identifier: The unique identifier of the gateway.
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
            self._with_raw_response.batch_put_gateway_rate_limits(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    def create_gateway_rate_limit(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRateLimitsRequest | GatewaysRateLimitsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGatewayRateLimitResponse:
        """Creates a rate limit for a gateway. Rate limits define throttling rules for each dimension that control
        request rates, token consumption rates, and concurrent connections through the gateway.

        Args:
            gateway_identifier: The unique identifier of the gateway to create the rate limit for.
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
            self._with_raw_response.create_gateway_rate_limit(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    def delete_gateway_rate_limit(
        self, gateway_identifier: str, rate_limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteGatewayRateLimitResponse:
        """Deletes a gateway rate limit.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to delete.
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
            self._with_raw_response.delete_gateway_rate_limit(
                gateway_identifier, rate_limit_id, request_options=request_options
            ),
        )

    def get_gateway_rate_limit(
        self, gateway_identifier: str, rate_limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGatewayRateLimitResponse:
        """Retrieves information about a gateway rate limit.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_gateway_rate_limit(
                gateway_identifier, rate_limit_id, request_options=request_options
            ),
        )

    def list_gateway_rate_limits(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGatewayRateLimitsResponse:
        """Lists all rate limits for a gateway. Results are paginated. Use the nextToken parameter to retrieve
        additional results.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: The token to use to retrieve the next page of results. Use the value returned in a previous
                ListGatewayRateLimits response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_gateway_rate_limits(
                gateway_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_gateway_rate_limit(
        self,
        gateway_identifier: str,
        rate_limit_id: str,
        *,
        body: (
            GatewaysRateLimitsRequestUpdateGatewayRateLimit | GatewaysRateLimitsRequestUpdateGatewayRateLimitDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGatewayRateLimitResponse:
        """Updates the entries of a gateway rate limit. The dimension keys are immutable after creation.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to update.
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
            self._with_raw_response.update_gateway_rate_limit(
                gateway_identifier, rate_limit_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RateLimitsWithRawResponse:
        return self._with_raw_response


class AsyncRateLimits:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRateLimitsWithRawResponse(client, server, auth)

    async def batch_put_gateway_rate_limits(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRateLimitsBatchRequest | GatewaysRateLimitsBatchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchPutGatewayRateLimitsResponse:
        """Atomically creates or updates multiple rate limits for a gateway. The operation updates existing limits with
        matching keys and creates new limits for new keys. If the operation fails, the service applies no changes. Retry
        the request after resolving the issue.

        Args:
            gateway_identifier: The unique identifier of the gateway.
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
            await self._with_raw_response.batch_put_gateway_rate_limits(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    async def create_gateway_rate_limit(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRateLimitsRequest | GatewaysRateLimitsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGatewayRateLimitResponse:
        """Creates a rate limit for a gateway. Rate limits define throttling rules for each dimension that control
        request rates, token consumption rates, and concurrent connections through the gateway.

        Args:
            gateway_identifier: The unique identifier of the gateway to create the rate limit for.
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
            await self._with_raw_response.create_gateway_rate_limit(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_gateway_rate_limit(
        self, gateway_identifier: str, rate_limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteGatewayRateLimitResponse:
        """Deletes a gateway rate limit.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to delete.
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
            await self._with_raw_response.delete_gateway_rate_limit(
                gateway_identifier, rate_limit_id, request_options=request_options
            ),
        )

    async def get_gateway_rate_limit(
        self, gateway_identifier: str, rate_limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGatewayRateLimitResponse:
        """Retrieves information about a gateway rate limit.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_gateway_rate_limit(
                gateway_identifier, rate_limit_id, request_options=request_options
            ),
        )

    async def list_gateway_rate_limits(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGatewayRateLimitsResponse:
        """Lists all rate limits for a gateway. Results are paginated. Use the nextToken parameter to retrieve
        additional results.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: The token to use to retrieve the next page of results. Use the value returned in a previous
                ListGatewayRateLimits response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_gateway_rate_limits(
                gateway_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_gateway_rate_limit(
        self,
        gateway_identifier: str,
        rate_limit_id: str,
        *,
        body: (
            GatewaysRateLimitsRequestUpdateGatewayRateLimit | GatewaysRateLimitsRequestUpdateGatewayRateLimitDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGatewayRateLimitResponse:
        """Updates the entries of a gateway rate limit. The dimension keys are immutable after creation.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to update.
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
            await self._with_raw_response.update_gateway_rate_limit(
                gateway_identifier, rate_limit_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRateLimitsWithRawResponse:
        return self._with_raw_response


class RateLimitsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_put_gateway_rate_limits(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRateLimitsBatchRequest | GatewaysRateLimitsBatchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutGatewayRateLimitsResponse, BatchPutGatewayRateLimitsErrorBody]:
        """Atomically creates or updates multiple rate limits for a gateway. The operation updates existing limits with
        matching keys and creates new limits for new keys. If the operation fails, the service applies no changes. Retry
        the request after resolving the issue.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits/batch"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRateLimitsBatchRequest | GatewaysRateLimitsBatchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchPutGatewayRateLimitsResponse],
            error_mapper=batch_put_gateway_rate_limits_error_mapper,
            request_options=request_options,
        )

    def create_gateway_rate_limit(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRateLimitsRequest | GatewaysRateLimitsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGatewayRateLimitResponse, CreateGatewayRateLimitErrorBody]:
        """Creates a rate limit for a gateway. Rate limits define throttling rules for each dimension that control
        request rates, token consumption rates, and concurrent connections through the gateway.

        Args:
            gateway_identifier: The unique identifier of the gateway to create the rate limit for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRateLimitsRequest | GatewaysRateLimitsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGatewayRateLimitResponse],
            error_mapper=create_gateway_rate_limit_error_mapper,
            request_options=request_options,
        )

    def delete_gateway_rate_limit(
        self, gateway_identifier: str, rate_limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGatewayRateLimitResponse, DeleteGatewayRateLimitErrorBody]:
        """Deletes a gateway rate limit.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("rateLimitId", rate_limit_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteGatewayRateLimitResponse],
            error_mapper=delete_gateway_rate_limit_error_mapper,
            request_options=request_options,
        )

    def get_gateway_rate_limit(
        self, gateway_identifier: str, rate_limit_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGatewayRateLimitResponse, GetGatewayRateLimitErrorBody]:
        """Retrieves information about a gateway rate limit.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("rateLimitId", rate_limit_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGatewayRateLimitResponse],
            error_mapper=get_gateway_rate_limit_error_mapper,
            request_options=request_options,
        )

    def list_gateway_rate_limits(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGatewayRateLimitsResponse, ListGatewayRateLimitsErrorBody]:
        """Lists all rate limits for a gateway. Results are paginated. Use the nextToken parameter to retrieve
        additional results.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: The token to use to retrieve the next page of results. Use the value returned in a previous
                ListGatewayRateLimits response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGatewayRateLimitsResponse],
            error_mapper=list_gateway_rate_limits_error_mapper,
            request_options=request_options,
        )

    def update_gateway_rate_limit(
        self,
        gateway_identifier: str,
        rate_limit_id: str,
        *,
        body: (
            GatewaysRateLimitsRequestUpdateGatewayRateLimit | GatewaysRateLimitsRequestUpdateGatewayRateLimitDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGatewayRateLimitResponse, UpdateGatewayRateLimitErrorBody]:
        """Updates the entries of a gateway rate limit. The dimension keys are immutable after creation.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("rateLimitId", rate_limit_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GatewaysRateLimitsRequestUpdateGatewayRateLimit
                    | GatewaysRateLimitsRequestUpdateGatewayRateLimitDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGatewayRateLimitResponse],
            error_mapper=update_gateway_rate_limit_error_mapper,
            request_options=request_options,
        )


class AsyncRateLimitsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_put_gateway_rate_limits(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRateLimitsBatchRequest | GatewaysRateLimitsBatchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutGatewayRateLimitsResponse, BatchPutGatewayRateLimitsErrorBody]:
        """Atomically creates or updates multiple rate limits for a gateway. The operation updates existing limits with
        matching keys and creates new limits for new keys. If the operation fails, the service applies no changes. Retry
        the request after resolving the issue.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits/batch"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRateLimitsBatchRequest | GatewaysRateLimitsBatchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchPutGatewayRateLimitsResponse],
            error_mapper=batch_put_gateway_rate_limits_error_mapper,
            request_options=request_options,
        )

    async def create_gateway_rate_limit(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRateLimitsRequest | GatewaysRateLimitsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGatewayRateLimitResponse, CreateGatewayRateLimitErrorBody]:
        """Creates a rate limit for a gateway. Rate limits define throttling rules for each dimension that control
        request rates, token consumption rates, and concurrent connections through the gateway.

        Args:
            gateway_identifier: The unique identifier of the gateway to create the rate limit for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRateLimitsRequest | GatewaysRateLimitsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGatewayRateLimitResponse],
            error_mapper=create_gateway_rate_limit_error_mapper,
            request_options=request_options,
        )

    async def delete_gateway_rate_limit(
        self, gateway_identifier: str, rate_limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGatewayRateLimitResponse, DeleteGatewayRateLimitErrorBody]:
        """Deletes a gateway rate limit.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("rateLimitId", rate_limit_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteGatewayRateLimitResponse],
            error_mapper=delete_gateway_rate_limit_error_mapper,
            request_options=request_options,
        )

    async def get_gateway_rate_limit(
        self, gateway_identifier: str, rate_limit_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGatewayRateLimitResponse, GetGatewayRateLimitErrorBody]:
        """Retrieves information about a gateway rate limit.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("rateLimitId", rate_limit_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGatewayRateLimitResponse],
            error_mapper=get_gateway_rate_limit_error_mapper,
            request_options=request_options,
        )

    async def list_gateway_rate_limits(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGatewayRateLimitsResponse, ListGatewayRateLimitsErrorBody]:
        """Lists all rate limits for a gateway. Results are paginated. Use the nextToken parameter to retrieve
        additional results.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: The token to use to retrieve the next page of results. Use the value returned in a previous
                ListGatewayRateLimits response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGatewayRateLimitsResponse],
            error_mapper=list_gateway_rate_limits_error_mapper,
            request_options=request_options,
        )

    async def update_gateway_rate_limit(
        self,
        gateway_identifier: str,
        rate_limit_id: str,
        *,
        body: (
            GatewaysRateLimitsRequestUpdateGatewayRateLimit | GatewaysRateLimitsRequestUpdateGatewayRateLimitDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGatewayRateLimitResponse, UpdateGatewayRateLimitErrorBody]:
        """Updates the entries of a gateway rate limit. The dimension keys are immutable after creation.

        Args:
            gateway_identifier: The unique identifier of the gateway.
            rate_limit_id: The unique identifier of the rate limit to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/rate-limits/{rateLimitId}"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("rateLimitId", rate_limit_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GatewaysRateLimitsRequestUpdateGatewayRateLimit
                    | GatewaysRateLimitsRequestUpdateGatewayRateLimitDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGatewayRateLimitResponse],
            error_mapper=update_gateway_rate_limit_error_mapper,
            request_options=request_options,
        )
