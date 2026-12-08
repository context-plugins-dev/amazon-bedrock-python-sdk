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
from ..errors.delete_knowledge_base_documents_error import (
    DeleteKnowledgeBaseDocumentsErrorBody,
    delete_knowledge_base_documents_error_mapper,
)
from ..errors.get_knowledge_base_documents_error import (
    GetKnowledgeBaseDocumentsErrorBody,
    get_knowledge_base_documents_error_mapper,
)
from ..errors.ingest_knowledge_base_documents_error import (
    IngestKnowledgeBaseDocumentsErrorBody,
    ingest_knowledge_base_documents_error_mapper,
)
from ..errors.list_knowledge_base_documents_error import (
    ListKnowledgeBaseDocumentsErrorBody,
    list_knowledge_base_documents_error_mapper,
)
from ..models.delete_knowledge_base_documents_response import DeleteKnowledgeBaseDocumentsResponse
from ..models.get_knowledge_base_documents_response import GetKnowledgeBaseDocumentsResponse
from ..models.ingest_knowledge_base_documents_response import IngestKnowledgeBaseDocumentsResponse
from ..models.knowledgebases_datasources_documents_delete_documents_request import (
    KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest,
    KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict,
)
from ..models.knowledgebases_datasources_documents_get_documents_request import (
    KnowledgebasesDatasourcesDocumentsGetDocumentsRequest,
    KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict,
)
from ..models.knowledgebases_datasources_documents_request import (
    KnowledgebasesDatasourcesDocumentsRequest,
    KnowledgebasesDatasourcesDocumentsRequestDict,
)
from ..models.knowledgebases_datasources_documents_request_list_knowledge_base_documents import (
    KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments,
    KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict,
)
from ..models.list_knowledge_base_documents_response import ListKnowledgeBaseDocumentsResponse
from ..server.server import Server


class Documents:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DocumentsWithRawResponse(client, server, auth)

    def delete_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest
            | KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteKnowledgeBaseDocumentsResponse:
        """Deletes documents from a data source and syncs the changes to the knowledge base that is connected to it. For
        more information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_knowledge_base_documents(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    def get_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsGetDocumentsRequest
            | KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetKnowledgeBaseDocumentsResponse:
        """Retrieves specific documents from a data source that is connected to a knowledge base. For more information,
        see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_knowledge_base_documents(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    def ingest_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: KnowledgebasesDatasourcesDocumentsRequest | KnowledgebasesDatasourcesDocumentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IngestKnowledgeBaseDocumentsResponse:
        """Ingests documents directly into the knowledge base that is connected to the data source. The dataSourceType
        specified in the content for each document must match the type of the data source that you specify in the
        header. For more information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User
        Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to ingest the documents into.
            data_source_id: The unique identifier of the data source connected to the knowledge base that you're adding
                documents to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.ingest_knowledge_base_documents(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    def list_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments
            | KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListKnowledgeBaseDocumentsResponse:
        """Retrieves all the documents contained in a data source that is connected to a knowledge base. For more
        information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_knowledge_base_documents(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DocumentsWithRawResponse:
        return self._with_raw_response


class AsyncDocuments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDocumentsWithRawResponse(client, server, auth)

    async def delete_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest
            | KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteKnowledgeBaseDocumentsResponse:
        """Deletes documents from a data source and syncs the changes to the knowledge base that is connected to it. For
        more information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_knowledge_base_documents(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    async def get_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsGetDocumentsRequest
            | KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetKnowledgeBaseDocumentsResponse:
        """Retrieves specific documents from a data source that is connected to a knowledge base. For more information,
        see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_knowledge_base_documents(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    async def ingest_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: KnowledgebasesDatasourcesDocumentsRequest | KnowledgebasesDatasourcesDocumentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IngestKnowledgeBaseDocumentsResponse:
        """Ingests documents directly into the knowledge base that is connected to the data source. The dataSourceType
        specified in the content for each document must match the type of the data source that you specify in the
        header. For more information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User
        Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to ingest the documents into.
            data_source_id: The unique identifier of the data source connected to the knowledge base that you're adding
                documents to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.ingest_knowledge_base_documents(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    async def list_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments
            | KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListKnowledgeBaseDocumentsResponse:
        """Retrieves all the documents contained in a data source that is connected to a knowledge base. For more
        information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_knowledge_base_documents(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDocumentsWithRawResponse:
        return self._with_raw_response


class DocumentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest
            | KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteKnowledgeBaseDocumentsResponse, DeleteKnowledgeBaseDocumentsErrorBody]:
        """Deletes documents from a data source and syncs the changes to the knowledge base that is connected to it. For
        more information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/deleteDocuments"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest
                    | KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteKnowledgeBaseDocumentsResponse],
            error_mapper=delete_knowledge_base_documents_error_mapper,
            request_options=request_options,
        )

    def get_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsGetDocumentsRequest
            | KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetKnowledgeBaseDocumentsResponse, GetKnowledgeBaseDocumentsErrorBody]:
        """Retrieves specific documents from a data source that is connected to a knowledge base. For more information,
        see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/getDocuments"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesDocumentsGetDocumentsRequest
                    | KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetKnowledgeBaseDocumentsResponse],
            error_mapper=get_knowledge_base_documents_error_mapper,
            request_options=request_options,
        )

    def ingest_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: KnowledgebasesDatasourcesDocumentsRequest | KnowledgebasesDatasourcesDocumentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IngestKnowledgeBaseDocumentsResponse, IngestKnowledgeBaseDocumentsErrorBody]:
        """Ingests documents directly into the knowledge base that is connected to the data source. The dataSourceType
        specified in the content for each document must match the type of the data source that you specify in the
        header. For more information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User
        Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to ingest the documents into.
            data_source_id: The unique identifier of the data source connected to the knowledge base that you're adding
                documents to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                KnowledgebasesDatasourcesDocumentsRequest | KnowledgebasesDatasourcesDocumentsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[IngestKnowledgeBaseDocumentsResponse],
            error_mapper=ingest_knowledge_base_documents_error_mapper,
            request_options=request_options,
        )

    def list_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments
            | KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListKnowledgeBaseDocumentsResponse, ListKnowledgeBaseDocumentsErrorBody]:
        """Retrieves all the documents contained in a data source that is connected to a knowledge base. For more
        information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments
                    | KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListKnowledgeBaseDocumentsResponse],
            error_mapper=list_knowledge_base_documents_error_mapper,
            request_options=request_options,
        )


class AsyncDocumentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest
            | KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteKnowledgeBaseDocumentsResponse, DeleteKnowledgeBaseDocumentsErrorBody]:
        """Deletes documents from a data source and syncs the changes to the knowledge base that is connected to it. For
        more information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/deleteDocuments"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest
                    | KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteKnowledgeBaseDocumentsResponse],
            error_mapper=delete_knowledge_base_documents_error_mapper,
            request_options=request_options,
        )

    async def get_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsGetDocumentsRequest
            | KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetKnowledgeBaseDocumentsResponse, GetKnowledgeBaseDocumentsErrorBody]:
        """Retrieves specific documents from a data source that is connected to a knowledge base. For more information,
        see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/getDocuments"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesDocumentsGetDocumentsRequest
                    | KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetKnowledgeBaseDocumentsResponse],
            error_mapper=get_knowledge_base_documents_error_mapper,
            request_options=request_options,
        )

    async def ingest_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: KnowledgebasesDatasourcesDocumentsRequest | KnowledgebasesDatasourcesDocumentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IngestKnowledgeBaseDocumentsResponse, IngestKnowledgeBaseDocumentsErrorBody]:
        """Ingests documents directly into the knowledge base that is connected to the data source. The dataSourceType
        specified in the content for each document must match the type of the data source that you specify in the
        header. For more information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User
        Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to ingest the documents into.
            data_source_id: The unique identifier of the data source connected to the knowledge base that you're adding
                documents to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                KnowledgebasesDatasourcesDocumentsRequest | KnowledgebasesDatasourcesDocumentsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[IngestKnowledgeBaseDocumentsResponse],
            error_mapper=ingest_knowledge_base_documents_error_mapper,
            request_options=request_options,
        )

    async def list_knowledge_base_documents(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments
            | KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListKnowledgeBaseDocumentsResponse, ListKnowledgeBaseDocumentsErrorBody]:
        """Retrieves all the documents contained in a data source that is connected to a knowledge base. For more
        information, see Ingest changes directly into a knowledge base in the Amazon Bedrock User Guide.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that is connected to the data source.
            data_source_id: The unique identifier of the data source that contains the documents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocuments
                    | KnowledgebasesDatasourcesDocumentsRequestListKnowledgeBaseDocumentsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListKnowledgeBaseDocumentsResponse],
            error_mapper=list_knowledge_base_documents_error_mapper,
            request_options=request_options,
        )
