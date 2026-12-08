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
from ..errors.create_evaluator_error import CreateEvaluatorErrorBody, create_evaluator_error_mapper
from ..errors.delete_evaluator_error import DeleteEvaluatorErrorBody, delete_evaluator_error_mapper
from ..errors.get_evaluator_error import GetEvaluatorErrorBody, get_evaluator_error_mapper
from ..errors.list_evaluators_error import ListEvaluatorsErrorBody, list_evaluators_error_mapper
from ..errors.update_evaluator_error import UpdateEvaluatorErrorBody, update_evaluator_error_mapper
from ..models.create_evaluator_response import CreateEvaluatorResponse
from ..models.delete_evaluator_response import DeleteEvaluatorResponse
from ..models.enums.included_data import IncludedDataOrStr
from ..models.evaluators_create_request import EvaluatorsCreateRequest, EvaluatorsCreateRequestDict
from ..models.evaluators_request import EvaluatorsRequest, EvaluatorsRequestDict
from ..models.get_evaluator_response import GetEvaluatorResponse
from ..models.list_evaluators_response import ListEvaluatorsResponse
from ..models.update_evaluator_response import UpdateEvaluatorResponse
from ..server.server import Server


class Evaluators:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EvaluatorsWithRawResponse(client, server, auth)

    def create_evaluator(
        self,
        *,
        body: EvaluatorsCreateRequest | EvaluatorsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEvaluatorResponse:
        """Creates a custom evaluator for agent quality assessment. Custom evaluators can use either LLM-as-a-Judge
        configurations with user-defined prompts, rating scales, and model settings, or code-based configurations with
        customer-managed Lambda functions to evaluate agent performance at tool call, trace, or session levels.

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
        return unwrap(self._with_raw_response.create_evaluator(body=body, request_options=request_options))

    def delete_evaluator(
        self, evaluator_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteEvaluatorResponse:
        """Deletes a custom evaluator. Builtin evaluators cannot be deleted. The evaluator must not be referenced by any
        active online evaluation configurations.

        Args:
            evaluator_id: The unique identifier of the evaluator to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_evaluator(evaluator_id, request_options=request_options))

    def get_evaluator(
        self,
        evaluator_id: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEvaluatorResponse:
        """Retrieves detailed information about an evaluator, including its configuration, status, and metadata. Works
        with both built-in and custom evaluators.

        Args:
            evaluator_id: The unique identifier of the evaluator to retrieve. Can be a built-in evaluator ID (e.g.,
                Builtin.Helpfulness) or a custom evaluator ID.
            included_data: Controls which data is returned in the response. ALL_DATA (default) returns the full
                evaluator including decrypted instructions and rating scale. For evaluators encrypted with a customer
                managed KMS key, this requires kms:Decrypt permission on the key. METADATA_ONLY returns evaluator
                metadata and model configuration without instructions or rating scale, and does not require any KMS
                permissions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_evaluator(
                evaluator_id, included_data=included_data, request_options=request_options
            ),
        )

    def list_evaluators(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEvaluatorsResponse:
        """Lists all available evaluators, including both builtin evaluators provided by the service and custom
        evaluators created by the user.

        Args:
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of evaluators to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_evaluators(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_evaluator(
        self,
        evaluator_id: str,
        *,
        body: EvaluatorsRequest | EvaluatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEvaluatorResponse:
        """Updates a custom evaluator's configuration, description, or evaluation level. Built-in evaluators cannot be
        updated. The evaluator must not be locked for modification.

        Args:
            evaluator_id: The unique identifier of the evaluator to update.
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
            self._with_raw_response.update_evaluator(evaluator_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EvaluatorsWithRawResponse:
        return self._with_raw_response


class AsyncEvaluators:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEvaluatorsWithRawResponse(client, server, auth)

    async def create_evaluator(
        self,
        *,
        body: EvaluatorsCreateRequest | EvaluatorsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEvaluatorResponse:
        """Creates a custom evaluator for agent quality assessment. Custom evaluators can use either LLM-as-a-Judge
        configurations with user-defined prompts, rating scales, and model settings, or code-based configurations with
        customer-managed Lambda functions to evaluate agent performance at tool call, trace, or session levels.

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
        return unwrap(await self._with_raw_response.create_evaluator(body=body, request_options=request_options))

    async def delete_evaluator(
        self, evaluator_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteEvaluatorResponse:
        """Deletes a custom evaluator. Builtin evaluators cannot be deleted. The evaluator must not be referenced by any
        active online evaluation configurations.

        Args:
            evaluator_id: The unique identifier of the evaluator to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_evaluator(evaluator_id, request_options=request_options))

    async def get_evaluator(
        self,
        evaluator_id: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEvaluatorResponse:
        """Retrieves detailed information about an evaluator, including its configuration, status, and metadata. Works
        with both built-in and custom evaluators.

        Args:
            evaluator_id: The unique identifier of the evaluator to retrieve. Can be a built-in evaluator ID (e.g.,
                Builtin.Helpfulness) or a custom evaluator ID.
            included_data: Controls which data is returned in the response. ALL_DATA (default) returns the full
                evaluator including decrypted instructions and rating scale. For evaluators encrypted with a customer
                managed KMS key, this requires kms:Decrypt permission on the key. METADATA_ONLY returns evaluator
                metadata and model configuration without instructions or rating scale, and does not require any KMS
                permissions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_evaluator(
                evaluator_id, included_data=included_data, request_options=request_options
            ),
        )

    async def list_evaluators(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEvaluatorsResponse:
        """Lists all available evaluators, including both builtin evaluators provided by the service and custom
        evaluators created by the user.

        Args:
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of evaluators to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_evaluators(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_evaluator(
        self,
        evaluator_id: str,
        *,
        body: EvaluatorsRequest | EvaluatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEvaluatorResponse:
        """Updates a custom evaluator's configuration, description, or evaluation level. Built-in evaluators cannot be
        updated. The evaluator must not be locked for modification.

        Args:
            evaluator_id: The unique identifier of the evaluator to update.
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
            await self._with_raw_response.update_evaluator(evaluator_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEvaluatorsWithRawResponse:
        return self._with_raw_response


class EvaluatorsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_evaluator(
        self,
        *,
        body: EvaluatorsCreateRequest | EvaluatorsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEvaluatorResponse, CreateEvaluatorErrorBody]:
        """Creates a custom evaluator for agent quality assessment. Custom evaluators can use either LLM-as-a-Judge
        configurations with user-defined prompts, rating scales, and model settings, or code-based configurations with
        customer-managed Lambda functions to evaluate agent performance at tool call, trace, or session levels.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluatorsCreateRequest | EvaluatorsCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEvaluatorResponse],
            error_mapper=create_evaluator_error_mapper,
            request_options=request_options,
        )

    def delete_evaluator(
        self, evaluator_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteEvaluatorResponse, DeleteEvaluatorErrorBody]:
        """Deletes a custom evaluator. Builtin evaluators cannot be deleted. The evaluator must not be referenced by any
        active online evaluation configurations.

        Args:
            evaluator_id: The unique identifier of the evaluator to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators/{evaluatorId}"),
            path_params=[param[str]("evaluatorId", evaluator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteEvaluatorResponse],
            error_mapper=delete_evaluator_error_mapper,
            request_options=request_options,
        )

    def get_evaluator(
        self,
        evaluator_id: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvaluatorResponse, GetEvaluatorErrorBody]:
        """Retrieves detailed information about an evaluator, including its configuration, status, and metadata. Works
        with both built-in and custom evaluators.

        Args:
            evaluator_id: The unique identifier of the evaluator to retrieve. Can be a built-in evaluator ID (e.g.,
                Builtin.Helpfulness) or a custom evaluator ID.
            included_data: Controls which data is returned in the response. ALL_DATA (default) returns the full
                evaluator including decrypted instructions and rating scale. For evaluators encrypted with a customer
                managed KMS key, this requires kms:Decrypt permission on the key. METADATA_ONLY returns evaluator
                metadata and model configuration without instructions or rating scale, and does not require any KMS
                permissions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators/{evaluatorId}"),
            path_params=[param[str]("evaluatorId", evaluator_id)],
            query_params=[param[IncludedDataOrStr | None]("includedData", included_data)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEvaluatorResponse],
            error_mapper=get_evaluator_error_mapper,
            request_options=request_options,
        )

    def list_evaluators(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEvaluatorsResponse, ListEvaluatorsErrorBody]:
        """Lists all available evaluators, including both builtin evaluators provided by the service and custom
        evaluators created by the user.

        Args:
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of evaluators to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEvaluatorsResponse],
            error_mapper=list_evaluators_error_mapper,
            request_options=request_options,
        )

    def update_evaluator(
        self,
        evaluator_id: str,
        *,
        body: EvaluatorsRequest | EvaluatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEvaluatorResponse, UpdateEvaluatorErrorBody]:
        """Updates a custom evaluator's configuration, description, or evaluation level. Built-in evaluators cannot be
        updated. The evaluator must not be locked for modification.

        Args:
            evaluator_id: The unique identifier of the evaluator to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators/{evaluatorId}"),
            path_params=[param[str]("evaluatorId", evaluator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluatorsRequest | EvaluatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEvaluatorResponse],
            error_mapper=update_evaluator_error_mapper,
            request_options=request_options,
        )


class AsyncEvaluatorsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_evaluator(
        self,
        *,
        body: EvaluatorsCreateRequest | EvaluatorsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEvaluatorResponse, CreateEvaluatorErrorBody]:
        """Creates a custom evaluator for agent quality assessment. Custom evaluators can use either LLM-as-a-Judge
        configurations with user-defined prompts, rating scales, and model settings, or code-based configurations with
        customer-managed Lambda functions to evaluate agent performance at tool call, trace, or session levels.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluatorsCreateRequest | EvaluatorsCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEvaluatorResponse],
            error_mapper=create_evaluator_error_mapper,
            request_options=request_options,
        )

    async def delete_evaluator(
        self, evaluator_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteEvaluatorResponse, DeleteEvaluatorErrorBody]:
        """Deletes a custom evaluator. Builtin evaluators cannot be deleted. The evaluator must not be referenced by any
        active online evaluation configurations.

        Args:
            evaluator_id: The unique identifier of the evaluator to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators/{evaluatorId}"),
            path_params=[param[str]("evaluatorId", evaluator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteEvaluatorResponse],
            error_mapper=delete_evaluator_error_mapper,
            request_options=request_options,
        )

    async def get_evaluator(
        self,
        evaluator_id: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvaluatorResponse, GetEvaluatorErrorBody]:
        """Retrieves detailed information about an evaluator, including its configuration, status, and metadata. Works
        with both built-in and custom evaluators.

        Args:
            evaluator_id: The unique identifier of the evaluator to retrieve. Can be a built-in evaluator ID (e.g.,
                Builtin.Helpfulness) or a custom evaluator ID.
            included_data: Controls which data is returned in the response. ALL_DATA (default) returns the full
                evaluator including decrypted instructions and rating scale. For evaluators encrypted with a customer
                managed KMS key, this requires kms:Decrypt permission on the key. METADATA_ONLY returns evaluator
                metadata and model configuration without instructions or rating scale, and does not require any KMS
                permissions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators/{evaluatorId}"),
            path_params=[param[str]("evaluatorId", evaluator_id)],
            query_params=[param[IncludedDataOrStr | None]("includedData", included_data)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEvaluatorResponse],
            error_mapper=get_evaluator_error_mapper,
            request_options=request_options,
        )

    async def list_evaluators(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEvaluatorsResponse, ListEvaluatorsErrorBody]:
        """Lists all available evaluators, including both builtin evaluators provided by the service and custom
        evaluators created by the user.

        Args:
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of evaluators to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEvaluatorsResponse],
            error_mapper=list_evaluators_error_mapper,
            request_options=request_options,
        )

    async def update_evaluator(
        self,
        evaluator_id: str,
        *,
        body: EvaluatorsRequest | EvaluatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEvaluatorResponse, UpdateEvaluatorErrorBody]:
        """Updates a custom evaluator's configuration, description, or evaluation level. Built-in evaluators cannot be
        updated. The evaluator must not be locked for modification.

        Args:
            evaluator_id: The unique identifier of the evaluator to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/evaluators/{evaluatorId}"),
            path_params=[param[str]("evaluatorId", evaluator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluatorsRequest | EvaluatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEvaluatorResponse],
            error_mapper=update_evaluator_error_mapper,
            request_options=request_options,
        )
