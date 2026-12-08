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
from ..errors.create_capacity_provider_error import (
    CreateCapacityProviderErrorBody,
    create_capacity_provider_error_mapper,
)
from ..errors.delete_capacity_provider_error import (
    DeleteCapacityProviderErrorBody,
    delete_capacity_provider_error_mapper,
)
from ..errors.get_capacity_provider_error import GetCapacityProviderErrorBody, get_capacity_provider_error_mapper
from ..errors.list_capacity_providers_error import ListCapacityProvidersErrorBody, list_capacity_providers_error_mapper
from ..errors.update_capacity_provider_error import (
    UpdateCapacityProviderErrorBody,
    update_capacity_provider_error_mapper,
)
from ..models.capacity_providers_request import CapacityProvidersRequest, CapacityProvidersRequestDict
from ..models.capacity_providers_request_update_capacity_provider import (
    CapacityProvidersRequestUpdateCapacityProvider,
    CapacityProvidersRequestUpdateCapacityProviderDict,
)
from ..models.create_capacity_provider_output import CreateCapacityProviderOutput
from ..models.delete_capacity_provider_output import DeleteCapacityProviderOutput
from ..models.get_capacity_provider_output import GetCapacityProviderOutput
from ..models.list_capacity_providers_output import ListCapacityProvidersOutput
from ..models.update_capacity_provider_output import UpdateCapacityProviderOutput
from ..server.server import Server


class CapacityProviders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CapacityProvidersWithRawResponse(client, server, auth)

    def create_capacity_provider(
        self,
        *,
        body: CapacityProvidersRequest | CapacityProvidersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCapacityProviderOutput:
        """Creates a capacity provider. A capacity provider defines the Amazon EC2 infrastructure for AgentCore Runtime,
        including the operating system, allowed instance types, networking, and storage. It also specifies the IAM
        permissions that AgentCore uses to manage those instances. The capacity provider name must be unique within your
        account. After you create the capacity provider, it enters a CREATING state and transitions to READY when it is
        available for use.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; RetryableConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_capacity_provider(body=body, request_options=request_options))

    def delete_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteCapacityProviderOutput:
        """Deletes a capacity provider. Before you delete a capacity provider, disassociate all agent runtimes and
        runtime versions that reference it. If any references remain, the operation fails.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider to delete.
            client_token: A unique, case-sensitive identifier to ensure that the API request completes no more than one
                time. If you don't specify this field, a value is randomly generated for you. If this token matches a
                previous request, the service ignores the request, but doesn't return an error. For more information,
                see Ensuring idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; RetryableConflictException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_capacity_provider(
                capacity_provider_id, client_token=client_token, request_options=request_options
            ),
        )

    def get_capacity_provider(
        self, capacity_provider_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCapacityProviderOutput:
        """Retrieves information about a capacity provider, including its status, permissions configuration, and compute
        configuration.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_capacity_provider(capacity_provider_id, request_options=request_options)
        )

    def list_capacity_providers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCapacityProvidersOutput:
        """Lists the capacity providers in your account and returns summary information for each one. To retrieve the
        full configuration for a specific capacity provider, use GetCapacityProvider. Results are paginated; use the
        nextToken parameter to retrieve additional results.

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
            self._with_raw_response.list_capacity_providers(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        body: (
            CapacityProvidersRequestUpdateCapacityProvider | CapacityProvidersRequestUpdateCapacityProviderDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCapacityProviderOutput:
        """Updates a capacity provider. Only the description can be changed. To change other configuration, such as
        instance types, networking, or storage, create a new capacity provider.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; RetryableConflictException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_capacity_provider(
                capacity_provider_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CapacityProvidersWithRawResponse:
        return self._with_raw_response


class AsyncCapacityProviders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCapacityProvidersWithRawResponse(client, server, auth)

    async def create_capacity_provider(
        self,
        *,
        body: CapacityProvidersRequest | CapacityProvidersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCapacityProviderOutput:
        """Creates a capacity provider. A capacity provider defines the Amazon EC2 infrastructure for AgentCore Runtime,
        including the operating system, allowed instance types, networking, and storage. It also specifies the IAM
        permissions that AgentCore uses to manage those instances. The capacity provider name must be unique within your
        account. After you create the capacity provider, it enters a CREATING state and transitions to READY when it is
        available for use.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; RetryableConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_capacity_provider(body=body, request_options=request_options)
        )

    async def delete_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteCapacityProviderOutput:
        """Deletes a capacity provider. Before you delete a capacity provider, disassociate all agent runtimes and
        runtime versions that reference it. If any references remain, the operation fails.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider to delete.
            client_token: A unique, case-sensitive identifier to ensure that the API request completes no more than one
                time. If you don't specify this field, a value is randomly generated for you. If this token matches a
                previous request, the service ignores the request, but doesn't return an error. For more information,
                see Ensuring idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; RetryableConflictException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_capacity_provider(
                capacity_provider_id, client_token=client_token, request_options=request_options
            ),
        )

    async def get_capacity_provider(
        self, capacity_provider_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCapacityProviderOutput:
        """Retrieves information about a capacity provider, including its status, permissions configuration, and compute
        configuration.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_capacity_provider(capacity_provider_id, request_options=request_options)
        )

    async def list_capacity_providers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCapacityProvidersOutput:
        """Lists the capacity providers in your account and returns summary information for each one. To retrieve the
        full configuration for a specific capacity provider, use GetCapacityProvider. Results are paginated; use the
        nextToken parameter to retrieve additional results.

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
            await self._with_raw_response.list_capacity_providers(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        body: (
            CapacityProvidersRequestUpdateCapacityProvider | CapacityProvidersRequestUpdateCapacityProviderDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCapacityProviderOutput:
        """Updates a capacity provider. Only the description can be changed. To change other configuration, such as
        instance types, networking, or storage, create a new capacity provider.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; RetryableConflictException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_capacity_provider(
                capacity_provider_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCapacityProvidersWithRawResponse:
        return self._with_raw_response


class CapacityProvidersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_capacity_provider(
        self,
        *,
        body: CapacityProvidersRequest | CapacityProvidersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCapacityProviderOutput, CreateCapacityProviderErrorBody]:
        """Creates a capacity provider. A capacity provider defines the Amazon EC2 infrastructure for AgentCore Runtime,
        including the operating system, allowed instance types, networking, and storage. It also specifies the IAM
        permissions that AgentCore uses to manage those instances. The capacity provider name must be unique within your
        account. After you create the capacity provider, it enters a CREATING state and transitions to READY when it is
        available for use.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/capacity-providers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CapacityProvidersRequest | CapacityProvidersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCapacityProviderOutput],
            error_mapper=create_capacity_provider_error_mapper,
            request_options=request_options,
        )

    def delete_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCapacityProviderOutput, DeleteCapacityProviderErrorBody]:
        """Deletes a capacity provider. Before you delete a capacity provider, disassociate all agent runtimes and
        runtime versions that reference it. If any references remain, the operation fails.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider to delete.
            client_token: A unique, case-sensitive identifier to ensure that the API request completes no more than one
                time. If you don't specify this field, a value is randomly generated for you. If this token matches a
                previous request, the service ignores the request, but doesn't return an error. For more information,
                see Ensuring idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/capacity-providers/{capacityProviderId}"
            ),
            path_params=[param[str]("capacityProviderId", capacity_provider_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCapacityProviderOutput],
            error_mapper=delete_capacity_provider_error_mapper,
            request_options=request_options,
        )

    def get_capacity_provider(
        self, capacity_provider_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCapacityProviderOutput, GetCapacityProviderErrorBody]:
        """Retrieves information about a capacity provider, including its status, permissions configuration, and compute
        configuration.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/capacity-providers/{capacityProviderId}"
            ),
            path_params=[param[str]("capacityProviderId", capacity_provider_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCapacityProviderOutput],
            error_mapper=get_capacity_provider_error_mapper,
            request_options=request_options,
        )

    def list_capacity_providers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCapacityProvidersOutput, ListCapacityProvidersErrorBody]:
        """Lists the capacity providers in your account and returns summary information for each one. To retrieve the
        full configuration for a specific capacity provider, use GetCapacityProvider. Results are paginated; use the
        nextToken parameter to retrieve additional results.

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
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/capacity-providers"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCapacityProvidersOutput],
            error_mapper=list_capacity_providers_error_mapper,
            request_options=request_options,
        )

    def update_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        body: (
            CapacityProvidersRequestUpdateCapacityProvider | CapacityProvidersRequestUpdateCapacityProviderDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCapacityProviderOutput, UpdateCapacityProviderErrorBody]:
        """Updates a capacity provider. Only the description can be changed. To change other configuration, such as
        instance types, networking, or storage, create a new capacity provider.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/capacity-providers/{capacityProviderId}"
            ),
            path_params=[param[str]("capacityProviderId", capacity_provider_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CapacityProvidersRequestUpdateCapacityProvider
                    | CapacityProvidersRequestUpdateCapacityProviderDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCapacityProviderOutput],
            error_mapper=update_capacity_provider_error_mapper,
            request_options=request_options,
        )


class AsyncCapacityProvidersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_capacity_provider(
        self,
        *,
        body: CapacityProvidersRequest | CapacityProvidersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCapacityProviderOutput, CreateCapacityProviderErrorBody]:
        """Creates a capacity provider. A capacity provider defines the Amazon EC2 infrastructure for AgentCore Runtime,
        including the operating system, allowed instance types, networking, and storage. It also specifies the IAM
        permissions that AgentCore uses to manage those instances. The capacity provider name must be unique within your
        account. After you create the capacity provider, it enters a CREATING state and transitions to READY when it is
        available for use.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/capacity-providers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CapacityProvidersRequest | CapacityProvidersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCapacityProviderOutput],
            error_mapper=create_capacity_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCapacityProviderOutput, DeleteCapacityProviderErrorBody]:
        """Deletes a capacity provider. Before you delete a capacity provider, disassociate all agent runtimes and
        runtime versions that reference it. If any references remain, the operation fails.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider to delete.
            client_token: A unique, case-sensitive identifier to ensure that the API request completes no more than one
                time. If you don't specify this field, a value is randomly generated for you. If this token matches a
                previous request, the service ignores the request, but doesn't return an error. For more information,
                see Ensuring idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/capacity-providers/{capacityProviderId}"
            ),
            path_params=[param[str]("capacityProviderId", capacity_provider_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCapacityProviderOutput],
            error_mapper=delete_capacity_provider_error_mapper,
            request_options=request_options,
        )

    async def get_capacity_provider(
        self, capacity_provider_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCapacityProviderOutput, GetCapacityProviderErrorBody]:
        """Retrieves information about a capacity provider, including its status, permissions configuration, and compute
        configuration.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/capacity-providers/{capacityProviderId}"
            ),
            path_params=[param[str]("capacityProviderId", capacity_provider_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCapacityProviderOutput],
            error_mapper=get_capacity_provider_error_mapper,
            request_options=request_options,
        )

    async def list_capacity_providers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCapacityProvidersOutput, ListCapacityProvidersErrorBody]:
        """Lists the capacity providers in your account and returns summary information for each one. To retrieve the
        full configuration for a specific capacity provider, use GetCapacityProvider. Results are paginated; use the
        nextToken parameter to retrieve additional results.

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
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/capacity-providers"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCapacityProvidersOutput],
            error_mapper=list_capacity_providers_error_mapper,
            request_options=request_options,
        )

    async def update_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        body: (
            CapacityProvidersRequestUpdateCapacityProvider | CapacityProvidersRequestUpdateCapacityProviderDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCapacityProviderOutput, UpdateCapacityProviderErrorBody]:
        """Updates a capacity provider. Only the description can be changed. To change other configuration, such as
        instance types, networking, or storage, create a new capacity provider.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/capacity-providers/{capacityProviderId}"
            ),
            path_params=[param[str]("capacityProviderId", capacity_provider_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CapacityProvidersRequestUpdateCapacityProvider
                    | CapacityProvidersRequestUpdateCapacityProviderDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCapacityProviderOutput],
            error_mapper=update_capacity_provider_error_mapper,
            request_options=request_options,
        )
