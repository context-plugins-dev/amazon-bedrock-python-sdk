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
from ..errors.create_vpc_configuration_error import (
    CreateVpcConfigurationErrorBody,
    create_vpc_configuration_error_mapper,
)
from ..errors.delete_vpc_configuration_error import (
    DeleteVpcConfigurationErrorBody,
    delete_vpc_configuration_error_mapper,
)
from ..errors.get_vpc_configuration_error import GetVpcConfigurationErrorBody, get_vpc_configuration_error_mapper
from ..errors.list_vpc_configurations_error import ListVpcConfigurationsErrorBody, list_vpc_configurations_error_mapper
from ..models.create_vpc_configuration_response import CreateVpcConfigurationResponse
from ..models.delete_vpc_configuration_response import DeleteVpcConfigurationResponse
from ..models.enums.status_list_vpc_configurations import StatusListVpcConfigurationsOrStr
from ..models.get_vpc_configuration_response import GetVpcConfigurationResponse
from ..models.knowledgebases_vpcconfigurations_request import (
    KnowledgebasesVpcconfigurationsRequest,
    KnowledgebasesVpcconfigurationsRequestDict,
)
from ..models.list_vpc_configurations_response import ListVpcConfigurationsResponse
from ..server.server import Server


class Vpcconfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcconfigurationsWithRawResponse(client, server, auth)

    def create_vpc_configuration(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesVpcconfigurationsRequest | KnowledgebasesVpcconfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateVpcConfigurationResponse:
        """Creates a VPC configuration that lets a knowledge base connect to a resource in your private VPC. This
        operation is asynchronous: it returns a vpcConfigurationId with status CREATING. Poll GetVpcConfiguration until
        the status becomes CREATED or CREATE_FAILED.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to associate this VPC configuration with.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_vpc_configuration(
                knowledge_base_id, body=body, request_options=request_options
            ),
        )

    def delete_vpc_configuration(
        self, knowledge_base_id: str, vpc_configuration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteVpcConfigurationResponse:
        """Deletes a VPC configuration. This operation is asynchronous: it returns status DELETING. Poll
        GetVpcConfiguration until it returns a ResourceNotFoundException, indicating the configuration is deleted.
        Delete requests are idempotent and safe to retry.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that owns the VPC configuration.
            vpc_configuration_id: The unique identifier of the VPC configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_vpc_configuration(
                knowledge_base_id, vpc_configuration_id, request_options=request_options
            ),
        )

    def get_vpc_configuration(
        self, knowledge_base_id: str, vpc_configuration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetVpcConfigurationResponse:
        """Returns the details and current status of a single VPC configuration. Use this operation to poll for the
        outcome of an asynchronous create or delete.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that owns the VPC configuration.
            vpc_configuration_id: The unique identifier of the VPC configuration to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_vpc_configuration(
                knowledge_base_id, vpc_configuration_id, request_options=request_options
            ),
        )

    def list_vpc_configurations(
        self,
        knowledge_base_id: str,
        *,
        status: StatusListVpcConfigurationsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListVpcConfigurationsResponse:
        """Returns a paginated list of the VPC configurations for a knowledge base. You can optionally filter by status.
        Use the nextToken parameter to retrieve additional results.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base whose VPC configurations you want to list.
            status: The status to filter the results by. Only VPC configurations with the specified status are returned.
            max_results: The maximum number of results to return in the response. If more results are available, the
                response returns a nextToken.
            next_token: A pagination token to retrieve the next page of results, returned in a previous response when
                more results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_vpc_configurations(
                knowledge_base_id,
                status=status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> VpcconfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncVpcconfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcconfigurationsWithRawResponse(client, server, auth)

    async def create_vpc_configuration(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesVpcconfigurationsRequest | KnowledgebasesVpcconfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateVpcConfigurationResponse:
        """Creates a VPC configuration that lets a knowledge base connect to a resource in your private VPC. This
        operation is asynchronous: it returns a vpcConfigurationId with status CREATING. Poll GetVpcConfiguration until
        the status becomes CREATED or CREATE_FAILED.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to associate this VPC configuration with.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_vpc_configuration(
                knowledge_base_id, body=body, request_options=request_options
            ),
        )

    async def delete_vpc_configuration(
        self,
        knowledge_base_id: str,
        vpc_configuration_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteVpcConfigurationResponse:
        """Deletes a VPC configuration. This operation is asynchronous: it returns status DELETING. Poll
        GetVpcConfiguration until it returns a ResourceNotFoundException, indicating the configuration is deleted.
        Delete requests are idempotent and safe to retry.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that owns the VPC configuration.
            vpc_configuration_id: The unique identifier of the VPC configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_configuration(
                knowledge_base_id, vpc_configuration_id, request_options=request_options
            ),
        )

    async def get_vpc_configuration(
        self,
        knowledge_base_id: str,
        vpc_configuration_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetVpcConfigurationResponse:
        """Returns the details and current status of a single VPC configuration. Use this operation to poll for the
        outcome of an asynchronous create or delete.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that owns the VPC configuration.
            vpc_configuration_id: The unique identifier of the VPC configuration to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_vpc_configuration(
                knowledge_base_id, vpc_configuration_id, request_options=request_options
            ),
        )

    async def list_vpc_configurations(
        self,
        knowledge_base_id: str,
        *,
        status: StatusListVpcConfigurationsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListVpcConfigurationsResponse:
        """Returns a paginated list of the VPC configurations for a knowledge base. You can optionally filter by status.
        Use the nextToken parameter to retrieve additional results.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base whose VPC configurations you want to list.
            status: The status to filter the results by. Only VPC configurations with the specified status are returned.
            max_results: The maximum number of results to return in the response. If more results are available, the
                response returns a nextToken.
            next_token: A pagination token to retrieve the next page of results, returned in a previous response when
                more results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_vpc_configurations(
                knowledge_base_id,
                status=status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVpcconfigurationsWithRawResponse:
        return self._with_raw_response


class VpcconfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_configuration(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesVpcconfigurationsRequest | KnowledgebasesVpcconfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcConfigurationResponse, CreateVpcConfigurationErrorBody]:
        """Creates a VPC configuration that lets a knowledge base connect to a resource in your private VPC. This
        operation is asynchronous: it returns a vpcConfigurationId with status CREATING. Poll GetVpcConfiguration until
        the status becomes CREATED or CREATE_FAILED.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to associate this VPC configuration with.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/vpcconfigurations/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[KnowledgebasesVpcconfigurationsRequest | KnowledgebasesVpcconfigurationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateVpcConfigurationResponse],
            error_mapper=create_vpc_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_vpc_configuration(
        self, knowledge_base_id: str, vpc_configuration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVpcConfigurationResponse, DeleteVpcConfigurationErrorBody]:
        """Deletes a VPC configuration. This operation is asynchronous: it returns status DELETING. Poll
        GetVpcConfiguration until it returns a ResourceNotFoundException, indicating the configuration is deleted.
        Delete requests are idempotent and safe to retry.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that owns the VPC configuration.
            vpc_configuration_id: The unique identifier of the VPC configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/vpcconfigurations/{vpcConfigurationId}"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("vpcConfigurationId", vpc_configuration_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteVpcConfigurationResponse],
            error_mapper=delete_vpc_configuration_error_mapper,
            request_options=request_options,
        )

    def get_vpc_configuration(
        self, knowledge_base_id: str, vpc_configuration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetVpcConfigurationResponse, GetVpcConfigurationErrorBody]:
        """Returns the details and current status of a single VPC configuration. Use this operation to poll for the
        outcome of an asynchronous create or delete.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that owns the VPC configuration.
            vpc_configuration_id: The unique identifier of the VPC configuration to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/vpcconfigurations/{vpcConfigurationId}"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("vpcConfigurationId", vpc_configuration_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetVpcConfigurationResponse],
            error_mapper=get_vpc_configuration_error_mapper,
            request_options=request_options,
        )

    def list_vpc_configurations(
        self,
        knowledge_base_id: str,
        *,
        status: StatusListVpcConfigurationsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVpcConfigurationsResponse, ListVpcConfigurationsErrorBody]:
        """Returns a paginated list of the VPC configurations for a knowledge base. You can optionally filter by status.
        Use the nextToken parameter to retrieve additional results.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base whose VPC configurations you want to list.
            status: The status to filter the results by. Only VPC configurations with the specified status are returned.
            max_results: The maximum number of results to return in the response. If more results are available, the
                response returns a nextToken.
            next_token: A pagination token to retrieve the next page of results, returned in a previous response when
                more results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/vpcconfigurations/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            query_params=[
                param[StatusListVpcConfigurationsOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVpcConfigurationsResponse],
            error_mapper=list_vpc_configurations_error_mapper,
            request_options=request_options,
        )


class AsyncVpcconfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpc_configuration(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesVpcconfigurationsRequest | KnowledgebasesVpcconfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcConfigurationResponse, CreateVpcConfigurationErrorBody]:
        """Creates a VPC configuration that lets a knowledge base connect to a resource in your private VPC. This
        operation is asynchronous: it returns a vpcConfigurationId with status CREATING. Poll GetVpcConfiguration until
        the status becomes CREATED or CREATE_FAILED.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to associate this VPC configuration with.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/vpcconfigurations/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[KnowledgebasesVpcconfigurationsRequest | KnowledgebasesVpcconfigurationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateVpcConfigurationResponse],
            error_mapper=create_vpc_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_vpc_configuration(
        self,
        knowledge_base_id: str,
        vpc_configuration_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteVpcConfigurationResponse, DeleteVpcConfigurationErrorBody]:
        """Deletes a VPC configuration. This operation is asynchronous: it returns status DELETING. Poll
        GetVpcConfiguration until it returns a ResourceNotFoundException, indicating the configuration is deleted.
        Delete requests are idempotent and safe to retry.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that owns the VPC configuration.
            vpc_configuration_id: The unique identifier of the VPC configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/vpcconfigurations/{vpcConfigurationId}"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("vpcConfigurationId", vpc_configuration_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteVpcConfigurationResponse],
            error_mapper=delete_vpc_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_vpc_configuration(
        self,
        knowledge_base_id: str,
        vpc_configuration_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetVpcConfigurationResponse, GetVpcConfigurationErrorBody]:
        """Returns the details and current status of a single VPC configuration. Use this operation to poll for the
        outcome of an asynchronous create or delete.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that owns the VPC configuration.
            vpc_configuration_id: The unique identifier of the VPC configuration to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/vpcconfigurations/{vpcConfigurationId}"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("vpcConfigurationId", vpc_configuration_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetVpcConfigurationResponse],
            error_mapper=get_vpc_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_vpc_configurations(
        self,
        knowledge_base_id: str,
        *,
        status: StatusListVpcConfigurationsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVpcConfigurationsResponse, ListVpcConfigurationsErrorBody]:
        """Returns a paginated list of the VPC configurations for a knowledge base. You can optionally filter by status.
        Use the nextToken parameter to retrieve additional results.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base whose VPC configurations you want to list.
            status: The status to filter the results by. Only VPC configurations with the specified status are returned.
            max_results: The maximum number of results to return in the response. If more results are available, the
                response returns a nextToken.
            next_token: A pagination token to retrieve the next page of results, returned in a previous response when
                more results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/vpcconfigurations/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            query_params=[
                param[StatusListVpcConfigurationsOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVpcConfigurationsResponse],
            error_mapper=list_vpc_configurations_error_mapper,
            request_options=request_options,
        )
