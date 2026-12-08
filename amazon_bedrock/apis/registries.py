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
from ..errors.create_registry_error import CreateRegistryErrorBody, create_registry_error_mapper
from ..errors.delete_registry_error import DeleteRegistryErrorBody, delete_registry_error_mapper
from ..errors.get_registry_error import GetRegistryErrorBody, get_registry_error_mapper
from ..errors.list_registries_error import ListRegistriesErrorBody, list_registries_error_mapper
from ..errors.update_registry_error import UpdateRegistryErrorBody, update_registry_error_mapper
from ..models.create_registry_response import CreateRegistryResponse
from ..models.delete_registry_response import DeleteRegistryResponse
from ..models.enums.authorizer_type_list_registries import AuthorizerTypeListRegistriesOrStr
from ..models.enums.status_list_registries import StatusListRegistriesOrStr
from ..models.get_registry_response import GetRegistryResponse
from ..models.list_registries_response import ListRegistriesResponse
from ..models.registries_request import RegistriesRequest, RegistriesRequestDict
from ..models.registries_request_update_registry import (
    RegistriesRequestUpdateRegistry,
    RegistriesRequestUpdateRegistryDict,
)
from ..models.update_registry_response import UpdateRegistryResponse
from ..server.server import Server


class Registries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RegistriesWithRawResponse(client, server, auth)

    def create_registry(
        self,
        *,
        body: RegistriesRequest | RegistriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRegistryResponse:
        """Creates a new registry in your Amazon Web Services account. A registry serves as a centralized catalog for
        organizing and managing registry records, including MCP servers, A2A agents, agent skills, and custom resource
        types. If you specify CUSTOM_JWT as the authorizerType, you must provide an authorizerConfiguration.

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
        return unwrap(self._with_raw_response.create_registry(body=body, request_options=request_options))

    def delete_registry(
        self, registry_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteRegistryResponse:
        """Deletes a registry. The registry must contain zero records before it can be deleted. This operation initiates
        the deletion process asynchronously.

        Args:
            registry_id: The identifier of the registry to delete. You can specify either the Amazon Resource Name (ARN)
                or the ID of the registry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_registry(registry_id, request_options=request_options))

    def get_registry(
        self, registry_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRegistryResponse:
        """Retrieves information about a specific registry.

        Args:
            registry_id: The identifier of the registry to retrieve. You can specify either the Amazon Resource Name
                (ARN) or the ID of the registry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_registry(registry_id, request_options=request_options))

    def list_registries(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListRegistriesOrStr | None = None,
        authorizer_type: AuthorizerTypeListRegistriesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRegistriesResponse:
        """Lists all registries in the account. You can optionally filter results by status using the status parameter,
        or by authorizer type using the authorizerType parameter.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            status: Filter registries by their current status. Possible values include CREATING, READY, UPDATING,
                CREATE_FAILED, UPDATE_FAILED, DELETING, and DELETE_FAILED.
            authorizer_type: Filter registries by their authorizer type. Possible values are CUSTOM_JWT and AWS_IAM. For
                more information about authorizer types, see the RegistryAuthorizerType enum.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_registries(
                max_results=max_results,
                next_token=next_token,
                status=status,
                authorizer_type=authorizer_type,
                request_options=request_options,
            ),
        )

    def update_registry(
        self,
        registry_id: str,
        *,
        body: RegistriesRequestUpdateRegistry | RegistriesRequestUpdateRegistryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRegistryResponse:
        """Updates an existing registry. This operation uses PATCH semantics, so you only need to specify the fields you
        want to change.

        Args:
            registry_id: The identifier of the registry to update. You can specify either the Amazon Resource Name (ARN)
                or the ID of the registry.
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
        return unwrap(self._with_raw_response.update_registry(registry_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RegistriesWithRawResponse:
        return self._with_raw_response


class AsyncRegistries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRegistriesWithRawResponse(client, server, auth)

    async def create_registry(
        self,
        *,
        body: RegistriesRequest | RegistriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRegistryResponse:
        """Creates a new registry in your Amazon Web Services account. A registry serves as a centralized catalog for
        organizing and managing registry records, including MCP servers, A2A agents, agent skills, and custom resource
        types. If you specify CUSTOM_JWT as the authorizerType, you must provide an authorizerConfiguration.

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
        return unwrap(await self._with_raw_response.create_registry(body=body, request_options=request_options))

    async def delete_registry(
        self, registry_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteRegistryResponse:
        """Deletes a registry. The registry must contain zero records before it can be deleted. This operation initiates
        the deletion process asynchronously.

        Args:
            registry_id: The identifier of the registry to delete. You can specify either the Amazon Resource Name (ARN)
                or the ID of the registry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_registry(registry_id, request_options=request_options))

    async def get_registry(
        self, registry_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRegistryResponse:
        """Retrieves information about a specific registry.

        Args:
            registry_id: The identifier of the registry to retrieve. You can specify either the Amazon Resource Name
                (ARN) or the ID of the registry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_registry(registry_id, request_options=request_options))

    async def list_registries(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListRegistriesOrStr | None = None,
        authorizer_type: AuthorizerTypeListRegistriesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRegistriesResponse:
        """Lists all registries in the account. You can optionally filter results by status using the status parameter,
        or by authorizer type using the authorizerType parameter.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            status: Filter registries by their current status. Possible values include CREATING, READY, UPDATING,
                CREATE_FAILED, UPDATE_FAILED, DELETING, and DELETE_FAILED.
            authorizer_type: Filter registries by their authorizer type. Possible values are CUSTOM_JWT and AWS_IAM. For
                more information about authorizer types, see the RegistryAuthorizerType enum.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_registries(
                max_results=max_results,
                next_token=next_token,
                status=status,
                authorizer_type=authorizer_type,
                request_options=request_options,
            ),
        )

    async def update_registry(
        self,
        registry_id: str,
        *,
        body: RegistriesRequestUpdateRegistry | RegistriesRequestUpdateRegistryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRegistryResponse:
        """Updates an existing registry. This operation uses PATCH semantics, so you only need to specify the fields you
        want to change.

        Args:
            registry_id: The identifier of the registry to update. You can specify either the Amazon Resource Name (ARN)
                or the ID of the registry.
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
            await self._with_raw_response.update_registry(registry_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRegistriesWithRawResponse:
        return self._with_raw_response


class RegistriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_registry(
        self,
        *,
        body: RegistriesRequest | RegistriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRegistryResponse, CreateRegistryErrorBody]:
        """Creates a new registry in your Amazon Web Services account. A registry serves as a centralized catalog for
        organizing and managing registry records, including MCP servers, A2A agents, agent skills, and custom resource
        types. If you specify CUSTOM_JWT as the authorizerType, you must provide an authorizerConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistriesRequest | RegistriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRegistryResponse],
            error_mapper=create_registry_error_mapper,
            request_options=request_options,
        )

    def delete_registry(
        self, registry_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRegistryResponse, DeleteRegistryErrorBody]:
        """Deletes a registry. The registry must contain zero records before it can be deleted. This operation initiates
        the deletion process asynchronously.

        Args:
            registry_id: The identifier of the registry to delete. You can specify either the Amazon Resource Name (ARN)
                or the ID of the registry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}"),
            path_params=[param[str]("registryId", registry_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteRegistryResponse],
            error_mapper=delete_registry_error_mapper,
            request_options=request_options,
        )

    def get_registry(
        self, registry_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRegistryResponse, GetRegistryErrorBody]:
        """Retrieves information about a specific registry.

        Args:
            registry_id: The identifier of the registry to retrieve. You can specify either the Amazon Resource Name
                (ARN) or the ID of the registry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}"),
            path_params=[param[str]("registryId", registry_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRegistryResponse],
            error_mapper=get_registry_error_mapper,
            request_options=request_options,
        )

    def list_registries(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListRegistriesOrStr | None = None,
        authorizer_type: AuthorizerTypeListRegistriesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRegistriesResponse, ListRegistriesErrorBody]:
        """Lists all registries in the account. You can optionally filter results by status using the status parameter,
        or by authorizer type using the authorizerType parameter.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            status: Filter registries by their current status. Possible values include CREATING, READY, UPDATING,
                CREATE_FAILED, UPDATE_FAILED, DELETING, and DELETE_FAILED.
            authorizer_type: Filter registries by their authorizer type. Possible values are CUSTOM_JWT and AWS_IAM. For
                more information about authorizer types, see the RegistryAuthorizerType enum.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[StatusListRegistriesOrStr | None]("status", status),
                param[AuthorizerTypeListRegistriesOrStr | None]("authorizerType", authorizer_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRegistriesResponse],
            error_mapper=list_registries_error_mapper,
            request_options=request_options,
        )

    def update_registry(
        self,
        registry_id: str,
        *,
        body: RegistriesRequestUpdateRegistry | RegistriesRequestUpdateRegistryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRegistryResponse, UpdateRegistryErrorBody]:
        """Updates an existing registry. This operation uses PATCH semantics, so you only need to specify the fields you
        want to change.

        Args:
            registry_id: The identifier of the registry to update. You can specify either the Amazon Resource Name (ARN)
                or the ID of the registry.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}"),
            path_params=[param[str]("registryId", registry_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistriesRequestUpdateRegistry | RegistriesRequestUpdateRegistryDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRegistryResponse],
            error_mapper=update_registry_error_mapper,
            request_options=request_options,
        )


class AsyncRegistriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_registry(
        self,
        *,
        body: RegistriesRequest | RegistriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRegistryResponse, CreateRegistryErrorBody]:
        """Creates a new registry in your Amazon Web Services account. A registry serves as a centralized catalog for
        organizing and managing registry records, including MCP servers, A2A agents, agent skills, and custom resource
        types. If you specify CUSTOM_JWT as the authorizerType, you must provide an authorizerConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistriesRequest | RegistriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRegistryResponse],
            error_mapper=create_registry_error_mapper,
            request_options=request_options,
        )

    async def delete_registry(
        self, registry_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRegistryResponse, DeleteRegistryErrorBody]:
        """Deletes a registry. The registry must contain zero records before it can be deleted. This operation initiates
        the deletion process asynchronously.

        Args:
            registry_id: The identifier of the registry to delete. You can specify either the Amazon Resource Name (ARN)
                or the ID of the registry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}"),
            path_params=[param[str]("registryId", registry_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteRegistryResponse],
            error_mapper=delete_registry_error_mapper,
            request_options=request_options,
        )

    async def get_registry(
        self, registry_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRegistryResponse, GetRegistryErrorBody]:
        """Retrieves information about a specific registry.

        Args:
            registry_id: The identifier of the registry to retrieve. You can specify either the Amazon Resource Name
                (ARN) or the ID of the registry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}"),
            path_params=[param[str]("registryId", registry_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRegistryResponse],
            error_mapper=get_registry_error_mapper,
            request_options=request_options,
        )

    async def list_registries(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListRegistriesOrStr | None = None,
        authorizer_type: AuthorizerTypeListRegistriesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRegistriesResponse, ListRegistriesErrorBody]:
        """Lists all registries in the account. You can optionally filter results by status using the status parameter,
        or by authorizer type using the authorizerType parameter.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            status: Filter registries by their current status. Possible values include CREATING, READY, UPDATING,
                CREATE_FAILED, UPDATE_FAILED, DELETING, and DELETE_FAILED.
            authorizer_type: Filter registries by their authorizer type. Possible values are CUSTOM_JWT and AWS_IAM. For
                more information about authorizer types, see the RegistryAuthorizerType enum.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[StatusListRegistriesOrStr | None]("status", status),
                param[AuthorizerTypeListRegistriesOrStr | None]("authorizerType", authorizer_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRegistriesResponse],
            error_mapper=list_registries_error_mapper,
            request_options=request_options,
        )

    async def update_registry(
        self,
        registry_id: str,
        *,
        body: RegistriesRequestUpdateRegistry | RegistriesRequestUpdateRegistryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRegistryResponse, UpdateRegistryErrorBody]:
        """Updates an existing registry. This operation uses PATCH semantics, so you only need to specify the fields you
        want to change.

        Args:
            registry_id: The identifier of the registry to update. You can specify either the Amazon Resource Name (ARN)
                or the ID of the registry.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}"),
            path_params=[param[str]("registryId", registry_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistriesRequestUpdateRegistry | RegistriesRequestUpdateRegistryDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRegistryResponse],
            error_mapper=update_registry_error_mapper,
            request_options=request_options,
        )
