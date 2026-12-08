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
from ..errors.get_ingestion_job_error import GetIngestionJobErrorBody, get_ingestion_job_error_mapper
from ..errors.list_ingestion_jobs_error import ListIngestionJobsErrorBody, list_ingestion_jobs_error_mapper
from ..errors.start_ingestion_job_error import StartIngestionJobErrorBody, start_ingestion_job_error_mapper
from ..models.get_ingestion_job_response import GetIngestionJobResponse
from ..models.knowledgebases_datasources_ingestionjobs_request import (
    KnowledgebasesDatasourcesIngestionjobsRequest,
    KnowledgebasesDatasourcesIngestionjobsRequestDict,
)
from ..models.knowledgebases_datasources_ingestionjobs_request_start_ingestion_job import (
    KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob,
    KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict,
)
from ..models.list_ingestion_jobs_response import ListIngestionJobsResponse
from ..models.start_ingestion_job_response import StartIngestionJobResponse
from ..server.server import Server


class Ingestionjobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IngestionjobsWithRawResponse(client, server, auth)

    def get_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        ingestion_job_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIngestionJobResponse:
        """Gets information about a data ingestion job. Data sources are ingested into your knowledge base so that Large
        Language Models (LLMs) can use your data.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job you want to get
                information on.
            data_source_id: The unique identifier of the data source for the data ingestion job you want to get
                information on.
            ingestion_job_id: The unique identifier of the data ingestion job you want to get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_ingestion_job(
                knowledge_base_id, data_source_id, ingestion_job_id, request_options=request_options
            ),
        )

    def list_ingestion_jobs(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesIngestionjobsRequest | KnowledgebasesDatasourcesIngestionjobsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIngestionJobsResponse:
        """Lists the data ingestion jobs for a data source. The list also includes information about each job.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the list of data ingestion jobs.
            data_source_id: The unique identifier of the data source for the list of data ingestion jobs.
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
            self._with_raw_response.list_ingestion_jobs(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    def start_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob
            | KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartIngestionJobResponse:
        """Begins a data ingestion job. Data sources are ingested into your knowledge base so that Large Language Models
        (LLMs) can use your data.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job.
            data_source_id: The unique identifier of the data source you want to ingest into your knowledge base.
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
            self._with_raw_response.start_ingestion_job(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IngestionjobsWithRawResponse:
        return self._with_raw_response


class AsyncIngestionjobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIngestionjobsWithRawResponse(client, server, auth)

    async def get_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        ingestion_job_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIngestionJobResponse:
        """Gets information about a data ingestion job. Data sources are ingested into your knowledge base so that Large
        Language Models (LLMs) can use your data.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job you want to get
                information on.
            data_source_id: The unique identifier of the data source for the data ingestion job you want to get
                information on.
            ingestion_job_id: The unique identifier of the data ingestion job you want to get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ingestion_job(
                knowledge_base_id, data_source_id, ingestion_job_id, request_options=request_options
            ),
        )

    async def list_ingestion_jobs(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesIngestionjobsRequest | KnowledgebasesDatasourcesIngestionjobsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIngestionJobsResponse:
        """Lists the data ingestion jobs for a data source. The list also includes information about each job.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the list of data ingestion jobs.
            data_source_id: The unique identifier of the data source for the list of data ingestion jobs.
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
            await self._with_raw_response.list_ingestion_jobs(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    async def start_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob
            | KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartIngestionJobResponse:
        """Begins a data ingestion job. Data sources are ingested into your knowledge base so that Large Language Models
        (LLMs) can use your data.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job.
            data_source_id: The unique identifier of the data source you want to ingest into your knowledge base.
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
            await self._with_raw_response.start_ingestion_job(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIngestionjobsWithRawResponse:
        return self._with_raw_response


class IngestionjobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        ingestion_job_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIngestionJobResponse, GetIngestionJobErrorBody]:
        """Gets information about a data ingestion job. Data sources are ingested into your knowledge base so that Large
        Language Models (LLMs) can use your data.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job you want to get
                information on.
            data_source_id: The unique identifier of the data source for the data ingestion job you want to get
                information on.
            ingestion_job_id: The unique identifier of the data ingestion job you want to get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/{ingestionJobId}"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("dataSourceId", data_source_id),
                param[str]("ingestionJobId", ingestion_job_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIngestionJobResponse],
            error_mapper=get_ingestion_job_error_mapper,
            request_options=request_options,
        )

    def list_ingestion_jobs(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesIngestionjobsRequest | KnowledgebasesDatasourcesIngestionjobsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIngestionJobsResponse, ListIngestionJobsErrorBody]:
        """Lists the data ingestion jobs for a data source. The list also includes information about each job.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the list of data ingestion jobs.
            data_source_id: The unique identifier of the data source for the list of data ingestion jobs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                KnowledgebasesDatasourcesIngestionjobsRequest | KnowledgebasesDatasourcesIngestionjobsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIngestionJobsResponse],
            error_mapper=list_ingestion_jobs_error_mapper,
            request_options=request_options,
        )

    def start_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob
            | KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartIngestionJobResponse, StartIngestionJobErrorBody]:
        """Begins a data ingestion job. Data sources are ingested into your knowledge base so that Large Language Models
        (LLMs) can use your data.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job.
            data_source_id: The unique identifier of the data source you want to ingest into your knowledge base.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob
                    | KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartIngestionJobResponse],
            error_mapper=start_ingestion_job_error_mapper,
            request_options=request_options,
        )


class AsyncIngestionjobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        ingestion_job_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIngestionJobResponse, GetIngestionJobErrorBody]:
        """Gets information about a data ingestion job. Data sources are ingested into your knowledge base so that Large
        Language Models (LLMs) can use your data.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job you want to get
                information on.
            data_source_id: The unique identifier of the data source for the data ingestion job you want to get
                information on.
            ingestion_job_id: The unique identifier of the data ingestion job you want to get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/{ingestionJobId}"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("dataSourceId", data_source_id),
                param[str]("ingestionJobId", ingestion_job_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIngestionJobResponse],
            error_mapper=get_ingestion_job_error_mapper,
            request_options=request_options,
        )

    async def list_ingestion_jobs(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesIngestionjobsRequest | KnowledgebasesDatasourcesIngestionjobsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIngestionJobsResponse, ListIngestionJobsErrorBody]:
        """Lists the data ingestion jobs for a data source. The list also includes information about each job.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the list of data ingestion jobs.
            data_source_id: The unique identifier of the data source for the list of data ingestion jobs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                KnowledgebasesDatasourcesIngestionjobsRequest | KnowledgebasesDatasourcesIngestionjobsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIngestionJobsResponse],
            error_mapper=list_ingestion_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_ingestion_job(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob
            | KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartIngestionJobResponse, StartIngestionJobErrorBody]:
        """Begins a data ingestion job. Data sources are ingested into your knowledge base so that Large Language Models
        (LLMs) can use your data.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base for the data ingestion job.
            data_source_id: The unique identifier of the data source you want to ingest into your knowledge base.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJob
                    | KnowledgebasesDatasourcesIngestionjobsRequestStartIngestionJobDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartIngestionJobResponse],
            error_mapper=start_ingestion_job_error_mapper,
            request_options=request_options,
        )
