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
from ..errors.create_gateway_target_error import CreateGatewayTargetErrorBody, create_gateway_target_error_mapper
from ..errors.delete_gateway_target_error import DeleteGatewayTargetErrorBody, delete_gateway_target_error_mapper
from ..errors.get_gateway_target_error import GetGatewayTargetErrorBody, get_gateway_target_error_mapper
from ..errors.list_gateway_targets_error import ListGatewayTargetsErrorBody, list_gateway_targets_error_mapper
from ..errors.update_gateway_target_error import UpdateGatewayTargetErrorBody, update_gateway_target_error_mapper
from ..models.create_gateway_target_response import CreateGatewayTargetResponse
from ..models.delete_gateway_target_response import DeleteGatewayTargetResponse
from ..models.gateways_targets_request import GatewaysTargetsRequest, GatewaysTargetsRequestDict
from ..models.gateways_targets_request_update_gateway_target import (
    GatewaysTargetsRequestUpdateGatewayTarget,
    GatewaysTargetsRequestUpdateGatewayTargetDict,
)
from ..models.get_gateway_target_response import GetGatewayTargetResponse
from ..models.list_gateway_targets_response import ListGatewayTargetsResponse
from ..models.update_gateway_target_response import UpdateGatewayTargetResponse
from ..server.server import Server


class Targets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TargetsWithRawResponse(client, server, auth)

    def create_gateway_target(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysTargetsRequest | GatewaysTargetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGatewayTargetResponse:
        """Creates a target for a gateway. A target defines an endpoint that the gateway can connect to.

        Args:
            gateway_identifier: The identifier of the gateway to create a target for.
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
            self._with_raw_response.create_gateway_target(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    def delete_gateway_target(
        self, gateway_identifier: str, target_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteGatewayTargetResponse:
        """Deletes a gateway target. You cannot delete a target that is in a pending authorization state
        (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH, or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete
        or fail before deleting the target.

        Args:
            gateway_identifier: The unique identifier of the gateway associated with the target.
            target_id: The unique identifier of the gateway target to delete.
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
            self._with_raw_response.delete_gateway_target(
                gateway_identifier, target_id, request_options=request_options
            ),
        )

    def get_gateway_target(
        self, gateway_identifier: str, target_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGatewayTargetResponse:
        """Retrieves information about a specific gateway target.

        Args:
            gateway_identifier: The identifier of the gateway that contains the target.
            target_id: The unique identifier of the target to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_gateway_target(gateway_identifier, target_id, request_options=request_options)
        )

    def list_gateway_targets(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGatewayTargetsResponse:
        """Lists all targets for a specific gateway.

        Args:
            gateway_identifier: The identifier of the gateway to list targets for.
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
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_gateway_targets(
                gateway_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_gateway_target(
        self,
        gateway_identifier: str,
        target_id: str,
        *,
        body: GatewaysTargetsRequestUpdateGatewayTarget | GatewaysTargetsRequestUpdateGatewayTargetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGatewayTargetResponse:
        """Updates an existing gateway target. You cannot update a target that is in a pending authorization state
        (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH, or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete
        or fail before updating the target.

        Args:
            gateway_identifier: The unique identifier of the gateway associated with the target.
            target_id: The unique identifier of the gateway target to update.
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
            self._with_raw_response.update_gateway_target(
                gateway_identifier, target_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TargetsWithRawResponse:
        return self._with_raw_response


class AsyncTargets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTargetsWithRawResponse(client, server, auth)

    async def create_gateway_target(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysTargetsRequest | GatewaysTargetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGatewayTargetResponse:
        """Creates a target for a gateway. A target defines an endpoint that the gateway can connect to.

        Args:
            gateway_identifier: The identifier of the gateway to create a target for.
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
            await self._with_raw_response.create_gateway_target(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_gateway_target(
        self, gateway_identifier: str, target_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteGatewayTargetResponse:
        """Deletes a gateway target. You cannot delete a target that is in a pending authorization state
        (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH, or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete
        or fail before deleting the target.

        Args:
            gateway_identifier: The unique identifier of the gateway associated with the target.
            target_id: The unique identifier of the gateway target to delete.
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
            await self._with_raw_response.delete_gateway_target(
                gateway_identifier, target_id, request_options=request_options
            ),
        )

    async def get_gateway_target(
        self, gateway_identifier: str, target_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGatewayTargetResponse:
        """Retrieves information about a specific gateway target.

        Args:
            gateway_identifier: The identifier of the gateway that contains the target.
            target_id: The unique identifier of the target to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_gateway_target(
                gateway_identifier, target_id, request_options=request_options
            ),
        )

    async def list_gateway_targets(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGatewayTargetsResponse:
        """Lists all targets for a specific gateway.

        Args:
            gateway_identifier: The identifier of the gateway to list targets for.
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
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_gateway_targets(
                gateway_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_gateway_target(
        self,
        gateway_identifier: str,
        target_id: str,
        *,
        body: GatewaysTargetsRequestUpdateGatewayTarget | GatewaysTargetsRequestUpdateGatewayTargetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGatewayTargetResponse:
        """Updates an existing gateway target. You cannot update a target that is in a pending authorization state
        (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH, or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete
        or fail before updating the target.

        Args:
            gateway_identifier: The unique identifier of the gateway associated with the target.
            target_id: The unique identifier of the gateway target to update.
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
            await self._with_raw_response.update_gateway_target(
                gateway_identifier, target_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTargetsWithRawResponse:
        return self._with_raw_response


class TargetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_gateway_target(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysTargetsRequest | GatewaysTargetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGatewayTargetResponse, CreateGatewayTargetErrorBody]:
        """Creates a target for a gateway. A target defines an endpoint that the gateway can connect to.

        Args:
            gateway_identifier: The identifier of the gateway to create a target for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysTargetsRequest | GatewaysTargetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGatewayTargetResponse],
            error_mapper=create_gateway_target_error_mapper,
            request_options=request_options,
        )

    def delete_gateway_target(
        self, gateway_identifier: str, target_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGatewayTargetResponse, DeleteGatewayTargetErrorBody]:
        """Deletes a gateway target. You cannot delete a target that is in a pending authorization state
        (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH, or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete
        or fail before deleting the target.

        Args:
            gateway_identifier: The unique identifier of the gateway associated with the target.
            target_id: The unique identifier of the gateway target to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/{targetId}/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("targetId", target_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteGatewayTargetResponse],
            error_mapper=delete_gateway_target_error_mapper,
            request_options=request_options,
        )

    def get_gateway_target(
        self, gateway_identifier: str, target_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGatewayTargetResponse, GetGatewayTargetErrorBody]:
        """Retrieves information about a specific gateway target.

        Args:
            gateway_identifier: The identifier of the gateway that contains the target.
            target_id: The unique identifier of the target to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/{targetId}/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("targetId", target_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGatewayTargetResponse],
            error_mapper=get_gateway_target_error_mapper,
            request_options=request_options,
        )

    def list_gateway_targets(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGatewayTargetsResponse, ListGatewayTargetsErrorBody]:
        """Lists all targets for a specific gateway.

        Args:
            gateway_identifier: The identifier of the gateway to list targets for.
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
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGatewayTargetsResponse],
            error_mapper=list_gateway_targets_error_mapper,
            request_options=request_options,
        )

    def update_gateway_target(
        self,
        gateway_identifier: str,
        target_id: str,
        *,
        body: GatewaysTargetsRequestUpdateGatewayTarget | GatewaysTargetsRequestUpdateGatewayTargetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGatewayTargetResponse, UpdateGatewayTargetErrorBody]:
        """Updates an existing gateway target. You cannot update a target that is in a pending authorization state
        (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH, or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete
        or fail before updating the target.

        Args:
            gateway_identifier: The unique identifier of the gateway associated with the target.
            target_id: The unique identifier of the gateway target to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/{targetId}/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("targetId", target_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GatewaysTargetsRequestUpdateGatewayTarget | GatewaysTargetsRequestUpdateGatewayTargetDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGatewayTargetResponse],
            error_mapper=update_gateway_target_error_mapper,
            request_options=request_options,
        )


class AsyncTargetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_gateway_target(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysTargetsRequest | GatewaysTargetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGatewayTargetResponse, CreateGatewayTargetErrorBody]:
        """Creates a target for a gateway. A target defines an endpoint that the gateway can connect to.

        Args:
            gateway_identifier: The identifier of the gateway to create a target for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysTargetsRequest | GatewaysTargetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGatewayTargetResponse],
            error_mapper=create_gateway_target_error_mapper,
            request_options=request_options,
        )

    async def delete_gateway_target(
        self, gateway_identifier: str, target_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGatewayTargetResponse, DeleteGatewayTargetErrorBody]:
        """Deletes a gateway target. You cannot delete a target that is in a pending authorization state
        (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH, or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete
        or fail before deleting the target.

        Args:
            gateway_identifier: The unique identifier of the gateway associated with the target.
            target_id: The unique identifier of the gateway target to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/{targetId}/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("targetId", target_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteGatewayTargetResponse],
            error_mapper=delete_gateway_target_error_mapper,
            request_options=request_options,
        )

    async def get_gateway_target(
        self, gateway_identifier: str, target_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGatewayTargetResponse, GetGatewayTargetErrorBody]:
        """Retrieves information about a specific gateway target.

        Args:
            gateway_identifier: The identifier of the gateway that contains the target.
            target_id: The unique identifier of the target to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/{targetId}/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("targetId", target_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGatewayTargetResponse],
            error_mapper=get_gateway_target_error_mapper,
            request_options=request_options,
        )

    async def list_gateway_targets(
        self,
        gateway_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGatewayTargetsResponse, ListGatewayTargetsErrorBody]:
        """Lists all targets for a specific gateway.

        Args:
            gateway_identifier: The identifier of the gateway to list targets for.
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
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGatewayTargetsResponse],
            error_mapper=list_gateway_targets_error_mapper,
            request_options=request_options,
        )

    async def update_gateway_target(
        self,
        gateway_identifier: str,
        target_id: str,
        *,
        body: GatewaysTargetsRequestUpdateGatewayTarget | GatewaysTargetsRequestUpdateGatewayTargetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGatewayTargetResponse, UpdateGatewayTargetErrorBody]:
        """Updates an existing gateway target. You cannot update a target that is in a pending authorization state
        (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH, or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete
        or fail before updating the target.

        Args:
            gateway_identifier: The unique identifier of the gateway associated with the target.
            target_id: The unique identifier of the gateway target to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/targets/{targetId}/"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier), param[str]("targetId", target_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GatewaysTargetsRequestUpdateGatewayTarget | GatewaysTargetsRequestUpdateGatewayTargetDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGatewayTargetResponse],
            error_mapper=update_gateway_target_error_mapper,
            request_options=request_options,
        )
