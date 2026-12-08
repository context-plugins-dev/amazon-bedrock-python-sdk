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
from ..errors.create_data_source_error import CreateDataSourceErrorBody, create_data_source_error_mapper
from ..errors.delete_data_source_error import DeleteDataSourceErrorBody, delete_data_source_error_mapper
from ..errors.get_data_source_error import GetDataSourceErrorBody, get_data_source_error_mapper
from ..errors.list_data_sources_error import ListDataSourcesErrorBody, list_data_sources_error_mapper
from ..errors.update_data_source_error import UpdateDataSourceErrorBody, update_data_source_error_mapper
from ..models.create_data_source_response import CreateDataSourceResponse
from ..models.delete_data_source_response import DeleteDataSourceResponse
from ..models.get_data_source_response import GetDataSourceResponse
from ..models.knowledgebases_datasources_request import (
    KnowledgebasesDatasourcesRequest,
    KnowledgebasesDatasourcesRequestDict,
)
from ..models.knowledgebases_datasources_request_list_data_sources import (
    KnowledgebasesDatasourcesRequestListDataSources,
    KnowledgebasesDatasourcesRequestListDataSourcesDict,
)
from ..models.knowledgebases_datasources_request_update_data_source import (
    KnowledgebasesDatasourcesRequestUpdateDataSource,
    KnowledgebasesDatasourcesRequestUpdateDataSourceDict,
)
from ..models.list_data_sources_response import ListDataSourcesResponse
from ..models.update_data_source_response import UpdateDataSourceResponse
from ..server.server import Server


class DataSources:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataSourcesWithRawResponse(client, server, auth)

    def create_data_source(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesDatasourcesRequest | KnowledgebasesDatasourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataSourceResponse:
        """Connects a knowledge base to a data source. You specify the configuration for the specific data source
        service in the dataSourceConfiguration field. You can't change the chunkingConfiguration after you create the
        data source connector.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to which to add the data source.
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
            self._with_raw_response.create_data_source(knowledge_base_id, body=body, request_options=request_options)
        )

    def delete_data_source(
        self, knowledge_base_id: str, data_source_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDataSourceResponse:
        """Deletes a data source from a knowledge base.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base from which to delete the data source.
            data_source_id: The unique identifier of the data source to delete.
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
            self._with_raw_response.delete_data_source(
                knowledge_base_id, data_source_id, request_options=request_options
            ),
        )

    def get_data_source(
        self, knowledge_base_id: str, data_source_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataSourceResponse:
        """Gets information about a data source.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data source.
            data_source_id: The unique identifier of the data source.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_data_source(knowledge_base_id, data_source_id, request_options=request_options)
        )

    def list_data_sources(
        self,
        knowledge_base_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesRequestListDataSources | KnowledgebasesDatasourcesRequestListDataSourcesDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSourcesResponse:
        """Lists the data sources in a knowledge base and information about each one.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for which to return a list of information.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_sources(knowledge_base_id, body=body, request_options=request_options)
        )

    def update_data_source(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesRequestUpdateDataSource
            | KnowledgebasesDatasourcesRequestUpdateDataSourceDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataSourceResponse:
        """Updates the configurations for a data source connector. You can't change the chunkingConfiguration after you
        create the data source connector. Specify the existing chunkingConfiguration.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data source.
            data_source_id: The unique identifier of the data source.
            body: The request body.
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
            self._with_raw_response.update_data_source(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataSourcesWithRawResponse:
        return self._with_raw_response


class AsyncDataSources:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataSourcesWithRawResponse(client, server, auth)

    async def create_data_source(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesDatasourcesRequest | KnowledgebasesDatasourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataSourceResponse:
        """Connects a knowledge base to a data source. You specify the configuration for the specific data source
        service in the dataSourceConfiguration field. You can't change the chunkingConfiguration after you create the
        data source connector.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to which to add the data source.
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
            await self._with_raw_response.create_data_source(
                knowledge_base_id, body=body, request_options=request_options
            ),
        )

    async def delete_data_source(
        self, knowledge_base_id: str, data_source_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDataSourceResponse:
        """Deletes a data source from a knowledge base.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base from which to delete the data source.
            data_source_id: The unique identifier of the data source to delete.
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
            await self._with_raw_response.delete_data_source(
                knowledge_base_id, data_source_id, request_options=request_options
            ),
        )

    async def get_data_source(
        self, knowledge_base_id: str, data_source_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataSourceResponse:
        """Gets information about a data source.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data source.
            data_source_id: The unique identifier of the data source.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_source(
                knowledge_base_id, data_source_id, request_options=request_options
            ),
        )

    async def list_data_sources(
        self,
        knowledge_base_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesRequestListDataSources | KnowledgebasesDatasourcesRequestListDataSourcesDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSourcesResponse:
        """Lists the data sources in a knowledge base and information about each one.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for which to return a list of information.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_sources(
                knowledge_base_id, body=body, request_options=request_options
            ),
        )

    async def update_data_source(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesRequestUpdateDataSource
            | KnowledgebasesDatasourcesRequestUpdateDataSourceDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataSourceResponse:
        """Updates the configurations for a data source connector. You can't change the chunkingConfiguration after you
        create the data source connector. Specify the existing chunkingConfiguration.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data source.
            data_source_id: The unique identifier of the data source.
            body: The request body.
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
            await self._with_raw_response.update_data_source(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataSourcesWithRawResponse:
        return self._with_raw_response


class DataSourcesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_source(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesDatasourcesRequest | KnowledgebasesDatasourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSourceResponse, CreateDataSourceErrorBody]:
        """Connects a knowledge base to a data source. You specify the configuration for the specific data source
        service in the dataSourceConfiguration field. You can't change the chunkingConfiguration after you create the
        data source connector.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to which to add the data source.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[KnowledgebasesDatasourcesRequest | KnowledgebasesDatasourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataSourceResponse],
            error_mapper=create_data_source_error_mapper,
            request_options=request_options,
        )

    def delete_data_source(
        self, knowledge_base_id: str, data_source_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDataSourceResponse, DeleteDataSourceErrorBody]:
        """Deletes a data source from a knowledge base.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base from which to delete the data source.
            data_source_id: The unique identifier of the data source to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDataSourceResponse],
            error_mapper=delete_data_source_error_mapper,
            request_options=request_options,
        )

    def get_data_source(
        self, knowledge_base_id: str, data_source_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSourceResponse, GetDataSourceErrorBody]:
        """Gets information about a data source.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data source.
            data_source_id: The unique identifier of the data source.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataSourceResponse],
            error_mapper=get_data_source_error_mapper,
            request_options=request_options,
        )

    def list_data_sources(
        self,
        knowledge_base_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesRequestListDataSources | KnowledgebasesDatasourcesRequestListDataSourcesDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourcesResponse, ListDataSourcesErrorBody]:
        """Lists the data sources in a knowledge base and information about each one.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for which to return a list of information.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesRequestListDataSources
                    | KnowledgebasesDatasourcesRequestListDataSourcesDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSourcesResponse],
            error_mapper=list_data_sources_error_mapper,
            request_options=request_options,
        )

    def update_data_source(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesRequestUpdateDataSource
            | KnowledgebasesDatasourcesRequestUpdateDataSourceDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataSourceResponse, UpdateDataSourceErrorBody]:
        """Updates the configurations for a data source connector. You can't change the chunkingConfiguration after you
        create the data source connector. Specify the existing chunkingConfiguration.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data source.
            data_source_id: The unique identifier of the data source.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesRequestUpdateDataSource
                    | KnowledgebasesDatasourcesRequestUpdateDataSourceDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataSourceResponse],
            error_mapper=update_data_source_error_mapper,
            request_options=request_options,
        )


class AsyncDataSourcesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_source(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesDatasourcesRequest | KnowledgebasesDatasourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSourceResponse, CreateDataSourceErrorBody]:
        """Connects a knowledge base to a data source. You specify the configuration for the specific data source
        service in the dataSourceConfiguration field. You can't change the chunkingConfiguration after you create the
        data source connector.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to which to add the data source.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[KnowledgebasesDatasourcesRequest | KnowledgebasesDatasourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataSourceResponse],
            error_mapper=create_data_source_error_mapper,
            request_options=request_options,
        )

    async def delete_data_source(
        self, knowledge_base_id: str, data_source_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDataSourceResponse, DeleteDataSourceErrorBody]:
        """Deletes a data source from a knowledge base.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base from which to delete the data source.
            data_source_id: The unique identifier of the data source to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDataSourceResponse],
            error_mapper=delete_data_source_error_mapper,
            request_options=request_options,
        )

    async def get_data_source(
        self, knowledge_base_id: str, data_source_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSourceResponse, GetDataSourceErrorBody]:
        """Gets information about a data source.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data source.
            data_source_id: The unique identifier of the data source.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataSourceResponse],
            error_mapper=get_data_source_error_mapper,
            request_options=request_options,
        )

    async def list_data_sources(
        self,
        knowledge_base_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesRequestListDataSources | KnowledgebasesDatasourcesRequestListDataSourcesDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourcesResponse, ListDataSourcesErrorBody]:
        """Lists the data sources in a knowledge base and information about each one.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for which to return a list of information.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesRequestListDataSources
                    | KnowledgebasesDatasourcesRequestListDataSourcesDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSourcesResponse],
            error_mapper=list_data_sources_error_mapper,
            request_options=request_options,
        )

    async def update_data_source(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesRequestUpdateDataSource
            | KnowledgebasesDatasourcesRequestUpdateDataSourceDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataSourceResponse, UpdateDataSourceErrorBody]:
        """Updates the configurations for a data source connector. You can't change the chunkingConfiguration after you
        create the data source connector. Specify the existing chunkingConfiguration.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data source.
            data_source_id: The unique identifier of the data source.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesRequestUpdateDataSource
                    | KnowledgebasesDatasourcesRequestUpdateDataSourceDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataSourceResponse],
            error_mapper=update_data_source_error_mapper,
            request_options=request_options,
        )
