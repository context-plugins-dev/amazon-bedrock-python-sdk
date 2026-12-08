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
from ..errors.create_gateway_error import CreateGatewayErrorBody, create_gateway_error_mapper
from ..errors.delete_gateway_error import DeleteGatewayErrorBody, delete_gateway_error_mapper
from ..errors.get_gateway_error import GetGatewayErrorBody, get_gateway_error_mapper
from ..errors.list_gateways_error import ListGatewaysErrorBody, list_gateways_error_mapper
from ..errors.update_gateway_error import UpdateGatewayErrorBody, update_gateway_error_mapper
from ..models.create_gateway_response import CreateGatewayResponse
from ..models.delete_gateway_response import DeleteGatewayResponse
from ..models.gateways_request import GatewaysRequest, GatewaysRequestDict
from ..models.gateways_request_update_gateway import GatewaysRequestUpdateGateway, GatewaysRequestUpdateGatewayDict
from ..models.get_gateway_response import GetGatewayResponse
from ..models.list_gateways_response import ListGatewaysResponse
from ..models.update_gateway_response import UpdateGatewayResponse
from ..server.server import Server


class Gateways:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GatewaysWithRawResponse(client, server, auth)

    def create_gateway(
        self,
        *,
        body: GatewaysRequest | GatewaysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGatewayResponse:
        """Creates a gateway for Amazon Bedrock Agent. A gateway serves as an integration point between your agent and
        external services. If you specify CUSTOM_JWT as the authorizerType, you must provide an authorizerConfiguration.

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
        return unwrap(self._with_raw_response.create_gateway(body=body, request_options=request_options))

    def delete_gateway(
        self, gateway_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteGatewayResponse:
        """Deletes a gateway.

        Args:
            gateway_identifier: The identifier of the gateway to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_gateway(gateway_identifier, request_options=request_options))

    def get_gateway(
        self, gateway_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGatewayResponse:
        """Retrieves information about a specific Gateway.

        Args:
            gateway_identifier: The identifier of the gateway to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_gateway(gateway_identifier, request_options=request_options))

    def list_gateways(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGatewaysResponse:
        """Lists all gateways in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_gateways(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_gateway(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRequestUpdateGateway | GatewaysRequestUpdateGatewayDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGatewayResponse:
        """Updates an existing gateway. Replaces the entire gateway configuration. Any optional field that you omit,
        including fields in protocolConfiguration, is reset. For information about retrieving the current configuration,
        see GetGateway.

        Args:
            gateway_identifier: The identifier of the gateway to update.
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
            self._with_raw_response.update_gateway(gateway_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GatewaysWithRawResponse:
        return self._with_raw_response


class AsyncGateways:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGatewaysWithRawResponse(client, server, auth)

    async def create_gateway(
        self,
        *,
        body: GatewaysRequest | GatewaysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGatewayResponse:
        """Creates a gateway for Amazon Bedrock Agent. A gateway serves as an integration point between your agent and
        external services. If you specify CUSTOM_JWT as the authorizerType, you must provide an authorizerConfiguration.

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
        return unwrap(await self._with_raw_response.create_gateway(body=body, request_options=request_options))

    async def delete_gateway(
        self, gateway_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteGatewayResponse:
        """Deletes a gateway.

        Args:
            gateway_identifier: The identifier of the gateway to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_gateway(gateway_identifier, request_options=request_options))

    async def get_gateway(
        self, gateway_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGatewayResponse:
        """Retrieves information about a specific Gateway.

        Args:
            gateway_identifier: The identifier of the gateway to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_gateway(gateway_identifier, request_options=request_options))

    async def list_gateways(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGatewaysResponse:
        """Lists all gateways in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_gateways(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_gateway(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRequestUpdateGateway | GatewaysRequestUpdateGatewayDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGatewayResponse:
        """Updates an existing gateway. Replaces the entire gateway configuration. Any optional field that you omit,
        including fields in protocolConfiguration, is reset. For information about retrieving the current configuration,
        see GetGateway.

        Args:
            gateway_identifier: The identifier of the gateway to update.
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
            await self._with_raw_response.update_gateway(gateway_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGatewaysWithRawResponse:
        return self._with_raw_response


class GatewaysWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_gateway(
        self,
        *,
        body: GatewaysRequest | GatewaysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGatewayResponse, CreateGatewayErrorBody]:
        """Creates a gateway for Amazon Bedrock Agent. A gateway serves as an integration point between your agent and
        external services. If you specify CUSTOM_JWT as the authorizerType, you must provide an authorizerConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRequest | GatewaysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGatewayResponse],
            error_mapper=create_gateway_error_mapper,
            request_options=request_options,
        )

    def delete_gateway(
        self, gateway_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGatewayResponse, DeleteGatewayErrorBody]:
        """Deletes a gateway.

        Args:
            gateway_identifier: The identifier of the gateway to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/{gatewayIdentifier}/"),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteGatewayResponse],
            error_mapper=delete_gateway_error_mapper,
            request_options=request_options,
        )

    def get_gateway(
        self, gateway_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGatewayResponse, GetGatewayErrorBody]:
        """Retrieves information about a specific Gateway.

        Args:
            gateway_identifier: The identifier of the gateway to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/{gatewayIdentifier}/"),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGatewayResponse],
            error_mapper=get_gateway_error_mapper,
            request_options=request_options,
        )

    def list_gateways(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGatewaysResponse, ListGatewaysErrorBody]:
        """Lists all gateways in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGatewaysResponse],
            error_mapper=list_gateways_error_mapper,
            request_options=request_options,
        )

    def update_gateway(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRequestUpdateGateway | GatewaysRequestUpdateGatewayDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGatewayResponse, UpdateGatewayErrorBody]:
        """Updates an existing gateway. Replaces the entire gateway configuration. Any optional field that you omit,
        including fields in protocolConfiguration, is reset. For information about retrieving the current configuration,
        see GetGateway.

        Args:
            gateway_identifier: The identifier of the gateway to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/{gatewayIdentifier}/"),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRequestUpdateGateway | GatewaysRequestUpdateGatewayDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGatewayResponse],
            error_mapper=update_gateway_error_mapper,
            request_options=request_options,
        )


class AsyncGatewaysWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_gateway(
        self,
        *,
        body: GatewaysRequest | GatewaysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGatewayResponse, CreateGatewayErrorBody]:
        """Creates a gateway for Amazon Bedrock Agent. A gateway serves as an integration point between your agent and
        external services. If you specify CUSTOM_JWT as the authorizerType, you must provide an authorizerConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRequest | GatewaysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGatewayResponse],
            error_mapper=create_gateway_error_mapper,
            request_options=request_options,
        )

    async def delete_gateway(
        self, gateway_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGatewayResponse, DeleteGatewayErrorBody]:
        """Deletes a gateway.

        Args:
            gateway_identifier: The identifier of the gateway to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/{gatewayIdentifier}/"),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteGatewayResponse],
            error_mapper=delete_gateway_error_mapper,
            request_options=request_options,
        )

    async def get_gateway(
        self, gateway_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGatewayResponse, GetGatewayErrorBody]:
        """Retrieves information about a specific Gateway.

        Args:
            gateway_identifier: The identifier of the gateway to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/{gatewayIdentifier}/"),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGatewayResponse],
            error_mapper=get_gateway_error_mapper,
            request_options=request_options,
        )

    async def list_gateways(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGatewaysResponse, ListGatewaysErrorBody]:
        """Lists all gateways in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGatewaysResponse],
            error_mapper=list_gateways_error_mapper,
            request_options=request_options,
        )

    async def update_gateway(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysRequestUpdateGateway | GatewaysRequestUpdateGatewayDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGatewayResponse, UpdateGatewayErrorBody]:
        """Updates an existing gateway. Replaces the entire gateway configuration. Any optional field that you omit,
        including fields in protocolConfiguration, is reset. For information about retrieving the current configuration,
        see GetGateway.

        Args:
            gateway_identifier: The identifier of the gateway to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/gateways/{gatewayIdentifier}/"),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysRequestUpdateGateway | GatewaysRequestUpdateGatewayDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGatewayResponse],
            error_mapper=update_gateway_error_mapper,
            request_options=request_options,
        )
