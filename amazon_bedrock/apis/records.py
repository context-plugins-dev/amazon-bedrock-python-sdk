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
from ..errors.create_registry_record_error import CreateRegistryRecordErrorBody, create_registry_record_error_mapper
from ..errors.delete_registry_record_error import DeleteRegistryRecordErrorBody, delete_registry_record_error_mapper
from ..errors.get_registry_record_error import GetRegistryRecordErrorBody, get_registry_record_error_mapper
from ..errors.list_registry_records_error import ListRegistryRecordsErrorBody, list_registry_records_error_mapper
from ..errors.update_registry_record_error import UpdateRegistryRecordErrorBody, update_registry_record_error_mapper
from ..models.create_registry_record_response import CreateRegistryRecordResponse
from ..models.enums.descriptor_type_list_registry_records import DescriptorTypeListRegistryRecordsOrStr
from ..models.enums.status_list_registry_records import StatusListRegistryRecordsOrStr
from ..models.get_registry_record_response import GetRegistryRecordResponse
from ..models.list_registry_records_response import ListRegistryRecordsResponse
from ..models.registries_records_request import RegistriesRecordsRequest, RegistriesRecordsRequestDict
from ..models.registries_records_request_update_registry_record import (
    RegistriesRecordsRequestUpdateRegistryRecord,
    RegistriesRecordsRequestUpdateRegistryRecordDict,
)
from ..models.update_registry_record_response import UpdateRegistryRecordResponse
from ..server.server import Server


class Records:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecordsWithRawResponse(client, server, auth)

    def create_registry_record(
        self,
        registry_id: str,
        *,
        body: RegistriesRecordsRequest | RegistriesRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRegistryRecordResponse:
        """Creates a new registry record within the specified registry. A registry record represents an individual AI
        resource's metadata in the registry. This could be an MCP server (and associated tools), A2A agent, agent skill,
        or a custom resource with a custom schema. The record is processed asynchronously and returns HTTP 202 Accepted.

        Args:
            registry_id: The identifier of the registry where the record will be created. You can specify either the
                Amazon Resource Name (ARN) or the ID of the registry.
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
            self._with_raw_response.create_registry_record(registry_id, body=body, request_options=request_options)
        )

    def delete_registry_record(
        self, registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a registry record. The record's status transitions to DELETING and the record is removed
        asynchronously.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to delete. You can specify either the Amazon Resource Name
                (ARN) or the ID of the record.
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
            self._with_raw_response.delete_registry_record(registry_id, record_id, request_options=request_options)
        )

    def get_registry_record(
        self, registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRegistryRecordResponse:
        """Retrieves information about a specific registry record.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to retrieve. You can specify either the Amazon Resource
                Name (ARN) or the ID of the record.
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
            self._with_raw_response.get_registry_record(registry_id, record_id, request_options=request_options)
        )

    def list_registry_records(
        self,
        registry_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        name: str | None = None,
        status: StatusListRegistryRecordsOrStr | None = None,
        descriptor_type: DescriptorTypeListRegistryRecordsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRegistryRecordsResponse:
        """Lists registry records within a registry. You can optionally filter results using the name, status, and
        descriptorType parameters. When multiple filters are specified, they are combined using AND logic.

        Args:
            registry_id: The identifier of the registry to list records from. You can specify either the Amazon Resource
                Name (ARN) or the ID of the registry.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            name: Filter registry records by name.
            status: Filter registry records by their current status. Possible values include CREATING, DRAFT, APPROVED,
                PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED.
            descriptor_type: Filter registry records by their descriptor type. Possible values are MCP, A2A, CUSTOM, and
                AGENT_SKILLS.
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
            self._with_raw_response.list_registry_records(
                registry_id,
                max_results=max_results,
                next_token=next_token,
                name=name,
                status=status,
                descriptor_type=descriptor_type,
                request_options=request_options,
            ),
        )

    def update_registry_record(
        self,
        registry_id: str,
        record_id: str,
        *,
        body: (
            RegistriesRecordsRequestUpdateRegistryRecord | RegistriesRecordsRequestUpdateRegistryRecordDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRegistryRecordResponse:
        """Updates an existing registry record. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change. The update is processed asynchronously and returns HTTP 202 Accepted.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to update. You can specify either the Amazon Resource Name
                (ARN) or the ID of the record.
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
            self._with_raw_response.update_registry_record(
                registry_id, record_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecordsWithRawResponse:
        return self._with_raw_response


class AsyncRecords:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecordsWithRawResponse(client, server, auth)

    async def create_registry_record(
        self,
        registry_id: str,
        *,
        body: RegistriesRecordsRequest | RegistriesRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRegistryRecordResponse:
        """Creates a new registry record within the specified registry. A registry record represents an individual AI
        resource's metadata in the registry. This could be an MCP server (and associated tools), A2A agent, agent skill,
        or a custom resource with a custom schema. The record is processed asynchronously and returns HTTP 202 Accepted.

        Args:
            registry_id: The identifier of the registry where the record will be created. You can specify either the
                Amazon Resource Name (ARN) or the ID of the registry.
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
            await self._with_raw_response.create_registry_record(
                registry_id, body=body, request_options=request_options
            ),
        )

    async def delete_registry_record(
        self, registry_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a registry record. The record's status transitions to DELETING and the record is removed
        asynchronously.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to delete. You can specify either the Amazon Resource Name
                (ARN) or the ID of the record.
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
            await self._with_raw_response.delete_registry_record(
                registry_id, record_id, request_options=request_options
            ),
        )

    async def get_registry_record(
        self, registry_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRegistryRecordResponse:
        """Retrieves information about a specific registry record.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to retrieve. You can specify either the Amazon Resource
                Name (ARN) or the ID of the record.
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
            await self._with_raw_response.get_registry_record(registry_id, record_id, request_options=request_options)
        )

    async def list_registry_records(
        self,
        registry_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        name: str | None = None,
        status: StatusListRegistryRecordsOrStr | None = None,
        descriptor_type: DescriptorTypeListRegistryRecordsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRegistryRecordsResponse:
        """Lists registry records within a registry. You can optionally filter results using the name, status, and
        descriptorType parameters. When multiple filters are specified, they are combined using AND logic.

        Args:
            registry_id: The identifier of the registry to list records from. You can specify either the Amazon Resource
                Name (ARN) or the ID of the registry.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            name: Filter registry records by name.
            status: Filter registry records by their current status. Possible values include CREATING, DRAFT, APPROVED,
                PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED.
            descriptor_type: Filter registry records by their descriptor type. Possible values are MCP, A2A, CUSTOM, and
                AGENT_SKILLS.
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
            await self._with_raw_response.list_registry_records(
                registry_id,
                max_results=max_results,
                next_token=next_token,
                name=name,
                status=status,
                descriptor_type=descriptor_type,
                request_options=request_options,
            ),
        )

    async def update_registry_record(
        self,
        registry_id: str,
        record_id: str,
        *,
        body: (
            RegistriesRecordsRequestUpdateRegistryRecord | RegistriesRecordsRequestUpdateRegistryRecordDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRegistryRecordResponse:
        """Updates an existing registry record. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change. The update is processed asynchronously and returns HTTP 202 Accepted.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to update. You can specify either the Amazon Resource Name
                (ARN) or the ID of the record.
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
            await self._with_raw_response.update_registry_record(
                registry_id, record_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecordsWithRawResponse:
        return self._with_raw_response


class RecordsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_registry_record(
        self,
        registry_id: str,
        *,
        body: RegistriesRecordsRequest | RegistriesRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRegistryRecordResponse, CreateRegistryRecordErrorBody]:
        """Creates a new registry record within the specified registry. A registry record represents an individual AI
        resource's metadata in the registry. This could be an MCP server (and associated tools), A2A agent, agent skill,
        or a custom resource with a custom schema. The record is processed asynchronously and returns HTTP 202 Accepted.

        Args:
            registry_id: The identifier of the registry where the record will be created. You can specify either the
                Amazon Resource Name (ARN) or the ID of the registry.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}/records"),
            path_params=[param[str]("registryId", registry_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistriesRecordsRequest | RegistriesRecordsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRegistryRecordResponse],
            error_mapper=create_registry_record_error_mapper,
            request_options=request_options,
        )

    def delete_registry_record(
        self, registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRegistryRecordErrorBody]:
        """Deletes a registry record. The record's status transitions to DELETING and the record is removed
        asynchronously.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to delete. You can specify either the Amazon Resource Name
                (ARN) or the ID of the record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_registry_record_error_mapper,
            request_options=request_options,
        )

    def get_registry_record(
        self, registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRegistryRecordResponse, GetRegistryRecordErrorBody]:
        """Retrieves information about a specific registry record.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to retrieve. You can specify either the Amazon Resource
                Name (ARN) or the ID of the record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRegistryRecordResponse],
            error_mapper=get_registry_record_error_mapper,
            request_options=request_options,
        )

    def list_registry_records(
        self,
        registry_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        name: str | None = None,
        status: StatusListRegistryRecordsOrStr | None = None,
        descriptor_type: DescriptorTypeListRegistryRecordsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRegistryRecordsResponse, ListRegistryRecordsErrorBody]:
        """Lists registry records within a registry. You can optionally filter results using the name, status, and
        descriptorType parameters. When multiple filters are specified, they are combined using AND logic.

        Args:
            registry_id: The identifier of the registry to list records from. You can specify either the Amazon Resource
                Name (ARN) or the ID of the registry.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            name: Filter registry records by name.
            status: Filter registry records by their current status. Possible values include CREATING, DRAFT, APPROVED,
                PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED.
            descriptor_type: Filter registry records by their descriptor type. Possible values are MCP, A2A, CUSTOM, and
                AGENT_SKILLS.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}/records"),
            path_params=[param[str]("registryId", registry_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("name", name),
                param[StatusListRegistryRecordsOrStr | None]("status", status),
                param[DescriptorTypeListRegistryRecordsOrStr | None]("descriptorType", descriptor_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRegistryRecordsResponse],
            error_mapper=list_registry_records_error_mapper,
            request_options=request_options,
        )

    def update_registry_record(
        self,
        registry_id: str,
        record_id: str,
        *,
        body: (
            RegistriesRecordsRequestUpdateRegistryRecord | RegistriesRecordsRequestUpdateRegistryRecordDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRegistryRecordResponse, UpdateRegistryRecordErrorBody]:
        """Updates an existing registry record. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change. The update is processed asynchronously and returns HTTP 202 Accepted.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to update. You can specify either the Amazon Resource Name
                (ARN) or the ID of the record.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RegistriesRecordsRequestUpdateRegistryRecord | RegistriesRecordsRequestUpdateRegistryRecordDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRegistryRecordResponse],
            error_mapper=update_registry_record_error_mapper,
            request_options=request_options,
        )


class AsyncRecordsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_registry_record(
        self,
        registry_id: str,
        *,
        body: RegistriesRecordsRequest | RegistriesRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRegistryRecordResponse, CreateRegistryRecordErrorBody]:
        """Creates a new registry record within the specified registry. A registry record represents an individual AI
        resource's metadata in the registry. This could be an MCP server (and associated tools), A2A agent, agent skill,
        or a custom resource with a custom schema. The record is processed asynchronously and returns HTTP 202 Accepted.

        Args:
            registry_id: The identifier of the registry where the record will be created. You can specify either the
                Amazon Resource Name (ARN) or the ID of the registry.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}/records"),
            path_params=[param[str]("registryId", registry_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistriesRecordsRequest | RegistriesRecordsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRegistryRecordResponse],
            error_mapper=create_registry_record_error_mapper,
            request_options=request_options,
        )

    async def delete_registry_record(
        self, registry_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRegistryRecordErrorBody]:
        """Deletes a registry record. The record's status transitions to DELETING and the record is removed
        asynchronously.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to delete. You can specify either the Amazon Resource Name
                (ARN) or the ID of the record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_registry_record_error_mapper,
            request_options=request_options,
        )

    async def get_registry_record(
        self, registry_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRegistryRecordResponse, GetRegistryRecordErrorBody]:
        """Retrieves information about a specific registry record.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to retrieve. You can specify either the Amazon Resource
                Name (ARN) or the ID of the record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRegistryRecordResponse],
            error_mapper=get_registry_record_error_mapper,
            request_options=request_options,
        )

    async def list_registry_records(
        self,
        registry_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        name: str | None = None,
        status: StatusListRegistryRecordsOrStr | None = None,
        descriptor_type: DescriptorTypeListRegistryRecordsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRegistryRecordsResponse, ListRegistryRecordsErrorBody]:
        """Lists registry records within a registry. You can optionally filter results using the name, status, and
        descriptorType parameters. When multiple filters are specified, they are combined using AND logic.

        Args:
            registry_id: The identifier of the registry to list records from. You can specify either the Amazon Resource
                Name (ARN) or the ID of the registry.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            name: Filter registry records by name.
            status: Filter registry records by their current status. Possible values include CREATING, DRAFT, APPROVED,
                PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED.
            descriptor_type: Filter registry records by their descriptor type. Possible values are MCP, A2A, CUSTOM, and
                AGENT_SKILLS.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/registries/{registryId}/records"),
            path_params=[param[str]("registryId", registry_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("name", name),
                param[StatusListRegistryRecordsOrStr | None]("status", status),
                param[DescriptorTypeListRegistryRecordsOrStr | None]("descriptorType", descriptor_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRegistryRecordsResponse],
            error_mapper=list_registry_records_error_mapper,
            request_options=request_options,
        )

    async def update_registry_record(
        self,
        registry_id: str,
        record_id: str,
        *,
        body: (
            RegistriesRecordsRequestUpdateRegistryRecord | RegistriesRecordsRequestUpdateRegistryRecordDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRegistryRecordResponse, UpdateRegistryRecordErrorBody]:
        """Updates an existing registry record. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change. The update is processed asynchronously and returns HTTP 202 Accepted.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to update. You can specify either the Amazon Resource Name
                (ARN) or the ID of the record.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RegistriesRecordsRequestUpdateRegistryRecord | RegistriesRecordsRequestUpdateRegistryRecordDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRegistryRecordResponse],
            error_mapper=update_registry_record_error_mapper,
            request_options=request_options,
        )
