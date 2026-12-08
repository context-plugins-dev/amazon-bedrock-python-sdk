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
from ..errors.create_configuration_bundle_error import (
    CreateConfigurationBundleErrorBody,
    create_configuration_bundle_error_mapper,
)
from ..errors.delete_configuration_bundle_error import (
    DeleteConfigurationBundleErrorBody,
    delete_configuration_bundle_error_mapper,
)
from ..errors.get_configuration_bundle_error import (
    GetConfigurationBundleErrorBody,
    get_configuration_bundle_error_mapper,
)
from ..errors.list_configuration_bundles_error import (
    ListConfigurationBundlesErrorBody,
    list_configuration_bundles_error_mapper,
)
from ..errors.update_configuration_bundle_error import (
    UpdateConfigurationBundleErrorBody,
    update_configuration_bundle_error_mapper,
)
from ..models.configuration_bundles_create_request import (
    ConfigurationBundlesCreateRequest,
    ConfigurationBundlesCreateRequestDict,
)
from ..models.configuration_bundles_request import ConfigurationBundlesRequest, ConfigurationBundlesRequestDict
from ..models.create_configuration_bundle_response import CreateConfigurationBundleResponse
from ..models.delete_configuration_bundle_response import DeleteConfigurationBundleResponse
from ..models.get_configuration_bundle_response import GetConfigurationBundleResponse
from ..models.list_configuration_bundles_response import ListConfigurationBundlesResponse
from ..models.update_configuration_bundle_response import UpdateConfigurationBundleResponse
from ..server.server import Server


class ConfigurationBundles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfigurationBundlesWithRawResponse(client, server, auth)

    def create_configuration_bundle(
        self,
        *,
        body: ConfigurationBundlesCreateRequest | ConfigurationBundlesCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConfigurationBundleResponse:
        """Creates a new configuration bundle resource. A configuration bundle stores versioned component configurations
        for agent evaluation workflows.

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
        return unwrap(self._with_raw_response.create_configuration_bundle(body=body, request_options=request_options))

    def delete_configuration_bundle(
        self, bundle_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteConfigurationBundleResponse:
        """Deletes a configuration bundle and all of its versions.

        Args:
            bundle_id: The unique identifier of the configuration bundle to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_configuration_bundle(bundle_id, request_options=request_options))

    def get_configuration_bundle(
        self, bundle_id: str, *, branch_name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetConfigurationBundleResponse:
        """Gets the latest version of a configuration bundle. By default, returns the latest version on the mainline
        branch. Use GetConfigurationBundleVersion to retrieve a specific historical version.

        Args:
            bundle_id: The unique identifier of the configuration bundle to retrieve.
            branch_name: The branch name to get the latest version from. If not specified, returns the latest version on
                the mainline branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_configuration_bundle(
                bundle_id, branch_name=branch_name, request_options=request_options
            ),
        )

    def list_configuration_bundles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConfigurationBundlesResponse:
        """Lists all configuration bundles in the account.

        Args:
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_configuration_bundles(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_configuration_bundle(
        self,
        bundle_id: str,
        *,
        body: ConfigurationBundlesRequest | ConfigurationBundlesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConfigurationBundleResponse:
        """Updates a configuration bundle by creating a new version with the specified changes. Each update creates a
        new version in the version history.

        Args:
            bundle_id: The unique identifier of the configuration bundle to update.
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
            self._with_raw_response.update_configuration_bundle(bundle_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ConfigurationBundlesWithRawResponse:
        return self._with_raw_response


class AsyncConfigurationBundles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfigurationBundlesWithRawResponse(client, server, auth)

    async def create_configuration_bundle(
        self,
        *,
        body: ConfigurationBundlesCreateRequest | ConfigurationBundlesCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConfigurationBundleResponse:
        """Creates a new configuration bundle resource. A configuration bundle stores versioned component configurations
        for agent evaluation workflows.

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
        return unwrap(
            await self._with_raw_response.create_configuration_bundle(body=body, request_options=request_options)
        )

    async def delete_configuration_bundle(
        self, bundle_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteConfigurationBundleResponse:
        """Deletes a configuration bundle and all of its versions.

        Args:
            bundle_id: The unique identifier of the configuration bundle to delete.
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
            await self._with_raw_response.delete_configuration_bundle(bundle_id, request_options=request_options)
        )

    async def get_configuration_bundle(
        self,
        bundle_id: str,
        *,
        branch_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConfigurationBundleResponse:
        """Gets the latest version of a configuration bundle. By default, returns the latest version on the mainline
        branch. Use GetConfigurationBundleVersion to retrieve a specific historical version.

        Args:
            bundle_id: The unique identifier of the configuration bundle to retrieve.
            branch_name: The branch name to get the latest version from. If not specified, returns the latest version on
                the mainline branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_configuration_bundle(
                bundle_id, branch_name=branch_name, request_options=request_options
            ),
        )

    async def list_configuration_bundles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConfigurationBundlesResponse:
        """Lists all configuration bundles in the account.

        Args:
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_configuration_bundles(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_configuration_bundle(
        self,
        bundle_id: str,
        *,
        body: ConfigurationBundlesRequest | ConfigurationBundlesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConfigurationBundleResponse:
        """Updates a configuration bundle by creating a new version with the specified changes. Each update creates a
        new version in the version history.

        Args:
            bundle_id: The unique identifier of the configuration bundle to update.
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
            await self._with_raw_response.update_configuration_bundle(
                bundle_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfigurationBundlesWithRawResponse:
        return self._with_raw_response


class ConfigurationBundlesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_configuration_bundle(
        self,
        *,
        body: ConfigurationBundlesCreateRequest | ConfigurationBundlesCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfigurationBundleResponse, CreateConfigurationBundleErrorBody]:
        """Creates a new configuration bundle resource. A configuration bundle stores versioned component configurations
        for agent evaluation workflows.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationBundlesCreateRequest | ConfigurationBundlesCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConfigurationBundleResponse],
            error_mapper=create_configuration_bundle_error_mapper,
            request_options=request_options,
        )

    def delete_configuration_bundle(
        self, bundle_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteConfigurationBundleResponse, DeleteConfigurationBundleErrorBody]:
        """Deletes a configuration bundle and all of its versions.

        Args:
            bundle_id: The unique identifier of the configuration bundle to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles/{bundleId}"),
            path_params=[param[str]("bundleId", bundle_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteConfigurationBundleResponse],
            error_mapper=delete_configuration_bundle_error_mapper,
            request_options=request_options,
        )

    def get_configuration_bundle(
        self, bundle_id: str, *, branch_name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConfigurationBundleResponse, GetConfigurationBundleErrorBody]:
        """Gets the latest version of a configuration bundle. By default, returns the latest version on the mainline
        branch. Use GetConfigurationBundleVersion to retrieve a specific historical version.

        Args:
            bundle_id: The unique identifier of the configuration bundle to retrieve.
            branch_name: The branch name to get the latest version from. If not specified, returns the latest version on
                the mainline branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles/{bundleId}"),
            path_params=[param[str]("bundleId", bundle_id)],
            query_params=[param[str | None]("branchName", branch_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfigurationBundleResponse],
            error_mapper=get_configuration_bundle_error_mapper,
            request_options=request_options,
        )

    def list_configuration_bundles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfigurationBundlesResponse, ListConfigurationBundlesErrorBody]:
        """Lists all configuration bundles in the account.

        Args:
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConfigurationBundlesResponse],
            error_mapper=list_configuration_bundles_error_mapper,
            request_options=request_options,
        )

    def update_configuration_bundle(
        self,
        bundle_id: str,
        *,
        body: ConfigurationBundlesRequest | ConfigurationBundlesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfigurationBundleResponse, UpdateConfigurationBundleErrorBody]:
        """Updates a configuration bundle by creating a new version with the specified changes. Each update creates a
        new version in the version history.

        Args:
            bundle_id: The unique identifier of the configuration bundle to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles/{bundleId}"),
            path_params=[param[str]("bundleId", bundle_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationBundlesRequest | ConfigurationBundlesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConfigurationBundleResponse],
            error_mapper=update_configuration_bundle_error_mapper,
            request_options=request_options,
        )


class AsyncConfigurationBundlesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_configuration_bundle(
        self,
        *,
        body: ConfigurationBundlesCreateRequest | ConfigurationBundlesCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfigurationBundleResponse, CreateConfigurationBundleErrorBody]:
        """Creates a new configuration bundle resource. A configuration bundle stores versioned component configurations
        for agent evaluation workflows.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationBundlesCreateRequest | ConfigurationBundlesCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConfigurationBundleResponse],
            error_mapper=create_configuration_bundle_error_mapper,
            request_options=request_options,
        )

    async def delete_configuration_bundle(
        self, bundle_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteConfigurationBundleResponse, DeleteConfigurationBundleErrorBody]:
        """Deletes a configuration bundle and all of its versions.

        Args:
            bundle_id: The unique identifier of the configuration bundle to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles/{bundleId}"),
            path_params=[param[str]("bundleId", bundle_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteConfigurationBundleResponse],
            error_mapper=delete_configuration_bundle_error_mapper,
            request_options=request_options,
        )

    async def get_configuration_bundle(
        self,
        bundle_id: str,
        *,
        branch_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfigurationBundleResponse, GetConfigurationBundleErrorBody]:
        """Gets the latest version of a configuration bundle. By default, returns the latest version on the mainline
        branch. Use GetConfigurationBundleVersion to retrieve a specific historical version.

        Args:
            bundle_id: The unique identifier of the configuration bundle to retrieve.
            branch_name: The branch name to get the latest version from. If not specified, returns the latest version on
                the mainline branch.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles/{bundleId}"),
            path_params=[param[str]("bundleId", bundle_id)],
            query_params=[param[str | None]("branchName", branch_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfigurationBundleResponse],
            error_mapper=get_configuration_bundle_error_mapper,
            request_options=request_options,
        )

    async def list_configuration_bundles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfigurationBundlesResponse, ListConfigurationBundlesErrorBody]:
        """Lists all configuration bundles in the account.

        Args:
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConfigurationBundlesResponse],
            error_mapper=list_configuration_bundles_error_mapper,
            request_options=request_options,
        )

    async def update_configuration_bundle(
        self,
        bundle_id: str,
        *,
        body: ConfigurationBundlesRequest | ConfigurationBundlesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfigurationBundleResponse, UpdateConfigurationBundleErrorBody]:
        """Updates a configuration bundle by creating a new version with the specified changes. Each update creates a
        new version in the version history.

        Args:
            bundle_id: The unique identifier of the configuration bundle to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/configuration-bundles/{bundleId}"),
            path_params=[param[str]("bundleId", bundle_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationBundlesRequest | ConfigurationBundlesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConfigurationBundleResponse],
            error_mapper=update_configuration_bundle_error_mapper,
            request_options=request_options,
        )
