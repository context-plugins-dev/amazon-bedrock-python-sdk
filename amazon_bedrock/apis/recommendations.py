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
from ..errors.delete_recommendation_error import DeleteRecommendationErrorBody, delete_recommendation_error_mapper
from ..errors.get_recommendation_error import GetRecommendationErrorBody, get_recommendation_error_mapper
from ..errors.list_recommendations_error import ListRecommendationsErrorBody, list_recommendations_error_mapper
from ..errors.start_recommendation_error import StartRecommendationErrorBody, start_recommendation_error_mapper
from ..models.delete_recommendation_response import DeleteRecommendationResponse
from ..models.enums.status_list_recommendations import StatusListRecommendationsOrStr
from ..models.get_recommendation_response import GetRecommendationResponse
from ..models.list_recommendations_response import ListRecommendationsResponse
from ..models.recommendations_request import RecommendationsRequest, RecommendationsRequestDict
from ..models.start_recommendation_response import StartRecommendationResponse
from ..server.server import Server


class Recommendations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecommendationsWithRawResponse(client, server, auth)

    def delete_recommendation(
        self, recommendation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteRecommendationResponse:
        """Deletes a recommendation and its associated results.

        Args:
            recommendation_id: The unique identifier of the recommendation to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_recommendation(recommendation_id, request_options=request_options))

    def get_recommendation(
        self, recommendation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRecommendationResponse:
        """Retrieves detailed information about a recommendation, including its configuration, status, and results.

        Args:
            recommendation_id: The unique identifier of the recommendation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_recommendation(recommendation_id, request_options=request_options))

    def list_recommendations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListRecommendationsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecommendationsResponse:
        """Lists all recommendations in the account, with optional filtering by status.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            status: Optional filter to return only recommendations with the specified status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_recommendations(
                max_results=max_results, next_token=next_token, status=status, request_options=request_options
            ),
        )

    def start_recommendation(
        self,
        *,
        body: RecommendationsRequest | RecommendationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartRecommendationResponse:
        """Starts a recommendation job that analyzes agent traces and generates optimization suggestions for system
        prompts or tool descriptions to improve agent performance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_recommendation(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RecommendationsWithRawResponse:
        return self._with_raw_response


class AsyncRecommendations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecommendationsWithRawResponse(client, server, auth)

    async def delete_recommendation(
        self, recommendation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteRecommendationResponse:
        """Deletes a recommendation and its associated results.

        Args:
            recommendation_id: The unique identifier of the recommendation to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_recommendation(recommendation_id, request_options=request_options)
        )

    async def get_recommendation(
        self, recommendation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRecommendationResponse:
        """Retrieves detailed information about a recommendation, including its configuration, status, and results.

        Args:
            recommendation_id: The unique identifier of the recommendation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_recommendation(recommendation_id, request_options=request_options)
        )

    async def list_recommendations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListRecommendationsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecommendationsResponse:
        """Lists all recommendations in the account, with optional filtering by status.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            status: Optional filter to return only recommendations with the specified status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_recommendations(
                max_results=max_results, next_token=next_token, status=status, request_options=request_options
            ),
        )

    async def start_recommendation(
        self,
        *,
        body: RecommendationsRequest | RecommendationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartRecommendationResponse:
        """Starts a recommendation job that analyzes agent traces and generates optimization suggestions for system
        prompts or tool descriptions to improve agent performance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_recommendation(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRecommendationsWithRawResponse:
        return self._with_raw_response


class RecommendationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_recommendation(
        self, recommendation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRecommendationResponse, DeleteRecommendationErrorBody]:
        """Deletes a recommendation and its associated results.

        Args:
            recommendation_id: The unique identifier of the recommendation to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/recommendations/{recommendationId}"),
            path_params=[param[str]("recommendationId", recommendation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteRecommendationResponse],
            error_mapper=delete_recommendation_error_mapper,
            request_options=request_options,
        )

    def get_recommendation(
        self, recommendation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRecommendationResponse, GetRecommendationErrorBody]:
        """Retrieves detailed information about a recommendation, including its configuration, status, and results.

        Args:
            recommendation_id: The unique identifier of the recommendation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recommendations/{recommendationId}"),
            path_params=[param[str]("recommendationId", recommendation_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRecommendationResponse],
            error_mapper=get_recommendation_error_mapper,
            request_options=request_options,
        )

    def list_recommendations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListRecommendationsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecommendationsResponse, ListRecommendationsErrorBody]:
        """Lists all recommendations in the account, with optional filtering by status.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            status: Optional filter to return only recommendations with the specified status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recommendations"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[StatusListRecommendationsOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRecommendationsResponse],
            error_mapper=list_recommendations_error_mapper,
            request_options=request_options,
        )

    def start_recommendation(
        self,
        *,
        body: RecommendationsRequest | RecommendationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartRecommendationResponse, StartRecommendationErrorBody]:
        """Starts a recommendation job that analyzes agent traces and generates optimization suggestions for system
        prompts or tool descriptions to improve agent performance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recommendations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecommendationsRequest | RecommendationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartRecommendationResponse],
            error_mapper=start_recommendation_error_mapper,
            request_options=request_options,
        )


class AsyncRecommendationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_recommendation(
        self, recommendation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRecommendationResponse, DeleteRecommendationErrorBody]:
        """Deletes a recommendation and its associated results.

        Args:
            recommendation_id: The unique identifier of the recommendation to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/recommendations/{recommendationId}"),
            path_params=[param[str]("recommendationId", recommendation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteRecommendationResponse],
            error_mapper=delete_recommendation_error_mapper,
            request_options=request_options,
        )

    async def get_recommendation(
        self, recommendation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRecommendationResponse, GetRecommendationErrorBody]:
        """Retrieves detailed information about a recommendation, including its configuration, status, and results.

        Args:
            recommendation_id: The unique identifier of the recommendation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recommendations/{recommendationId}"),
            path_params=[param[str]("recommendationId", recommendation_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRecommendationResponse],
            error_mapper=get_recommendation_error_mapper,
            request_options=request_options,
        )

    async def list_recommendations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListRecommendationsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecommendationsResponse, ListRecommendationsErrorBody]:
        """Lists all recommendations in the account, with optional filtering by status.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            status: Optional filter to return only recommendations with the specified status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/recommendations"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[StatusListRecommendationsOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRecommendationsResponse],
            error_mapper=list_recommendations_error_mapper,
            request_options=request_options,
        )

    async def start_recommendation(
        self,
        *,
        body: RecommendationsRequest | RecommendationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartRecommendationResponse, StartRecommendationErrorBody]:
        """Starts a recommendation job that analyzes agent traces and generates optimization suggestions for system
        prompts or tool descriptions to improve agent performance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/recommendations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecommendationsRequest | RecommendationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartRecommendationResponse],
            error_mapper=start_recommendation_error_mapper,
            request_options=request_options,
        )
