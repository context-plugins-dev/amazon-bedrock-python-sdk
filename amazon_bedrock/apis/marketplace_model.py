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
from ..errors.create_marketplace_model_endpoint_error import (
    CreateMarketplaceModelEndpointErrorBody,
    create_marketplace_model_endpoint_error_mapper,
)
from ..errors.delete_marketplace_model_endpoint_error import (
    DeleteMarketplaceModelEndpointErrorBody,
    delete_marketplace_model_endpoint_error_mapper,
)
from ..errors.get_marketplace_model_endpoint_error import (
    GetMarketplaceModelEndpointErrorBody,
    get_marketplace_model_endpoint_error_mapper,
)
from ..errors.list_marketplace_model_endpoints_error import (
    ListMarketplaceModelEndpointsErrorBody,
    list_marketplace_model_endpoints_error_mapper,
)
from ..errors.update_marketplace_model_endpoint_error import (
    UpdateMarketplaceModelEndpointErrorBody,
    update_marketplace_model_endpoint_error_mapper,
)
from ..models.create_marketplace_model_endpoint_response import CreateMarketplaceModelEndpointResponse
from ..models.get_marketplace_model_endpoint_response import GetMarketplaceModelEndpointResponse
from ..models.list_marketplace_model_endpoints_response import ListMarketplaceModelEndpointsResponse
from ..models.marketplace_model_endpoints_request import (
    MarketplaceModelEndpointsRequest,
    MarketplaceModelEndpointsRequestDict,
)
from ..models.marketplace_model_endpoints_request_update_marketplace_model_endpoint import (
    MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint,
    MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict,
)
from ..models.update_marketplace_model_endpoint_response import UpdateMarketplaceModelEndpointResponse
from ..server.server import Server


class MarketplaceModel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MarketplaceModelWithRawResponse(client, server, auth)

    def create_marketplace_model_endpoint(
        self,
        *,
        body: MarketplaceModelEndpointsRequest | MarketplaceModelEndpointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMarketplaceModelEndpointResponse:
        """Creates an endpoint for a model from Amazon Bedrock Marketplace. The endpoint is hosted by Amazon SageMaker.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_marketplace_model_endpoint(body=body, request_options=request_options)
        )

    def delete_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_marketplace_model_endpoint(endpoint_arn, request_options=request_options)
        )

    def get_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMarketplaceModelEndpointResponse:
        """Retrieves details about a specific endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_marketplace_model_endpoint(endpoint_arn, request_options=request_options)
        )

    def list_marketplace_model_endpoints(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        model_source_identifier: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMarketplaceModelEndpointsResponse:
        """Lists the endpoints for models from Amazon Bedrock Marketplace in your Amazon Web Services account.

        Args:
            max_results: The maximum number of results to return in a single call. If more results are available, the
                operation returns a NextToken value.
            next_token: The token for the next set of results. You receive this token from a previous
                ListMarketplaceModelEndpoints call.
            model_source_identifier: If specified, only endpoints for the given model source identifier are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_marketplace_model_endpoints(
                max_results=max_results,
                next_token=next_token,
                model_source_identifier=model_source_identifier,
                request_options=request_options,
            ),
        )

    def update_marketplace_model_endpoint(
        self,
        endpoint_arn: str,
        *,
        body: (
            MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint
            | MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateMarketplaceModelEndpointResponse:
        """Updates the configuration of an existing endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_marketplace_model_endpoint(
                endpoint_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MarketplaceModelWithRawResponse:
        return self._with_raw_response


class AsyncMarketplaceModel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMarketplaceModelWithRawResponse(client, server, auth)

    async def create_marketplace_model_endpoint(
        self,
        *,
        body: MarketplaceModelEndpointsRequest | MarketplaceModelEndpointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMarketplaceModelEndpointResponse:
        """Creates an endpoint for a model from Amazon Bedrock Marketplace. The endpoint is hosted by Amazon SageMaker.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_marketplace_model_endpoint(body=body, request_options=request_options)
        )

    async def delete_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_marketplace_model_endpoint(
                endpoint_arn, request_options=request_options
            ),
        )

    async def get_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMarketplaceModelEndpointResponse:
        """Retrieves details about a specific endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_marketplace_model_endpoint(endpoint_arn, request_options=request_options)
        )

    async def list_marketplace_model_endpoints(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        model_source_identifier: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMarketplaceModelEndpointsResponse:
        """Lists the endpoints for models from Amazon Bedrock Marketplace in your Amazon Web Services account.

        Args:
            max_results: The maximum number of results to return in a single call. If more results are available, the
                operation returns a NextToken value.
            next_token: The token for the next set of results. You receive this token from a previous
                ListMarketplaceModelEndpoints call.
            model_source_identifier: If specified, only endpoints for the given model source identifier are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_marketplace_model_endpoints(
                max_results=max_results,
                next_token=next_token,
                model_source_identifier=model_source_identifier,
                request_options=request_options,
            ),
        )

    async def update_marketplace_model_endpoint(
        self,
        endpoint_arn: str,
        *,
        body: (
            MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint
            | MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateMarketplaceModelEndpointResponse:
        """Updates the configuration of an existing endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_marketplace_model_endpoint(
                endpoint_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMarketplaceModelWithRawResponse:
        return self._with_raw_response


class MarketplaceModelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_marketplace_model_endpoint(
        self,
        *,
        body: MarketplaceModelEndpointsRequest | MarketplaceModelEndpointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMarketplaceModelEndpointResponse, CreateMarketplaceModelEndpointErrorBody]:
        """Creates an endpoint for a model from Amazon Bedrock Marketplace. The endpoint is hosted by Amazon SageMaker.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MarketplaceModelEndpointsRequest | MarketplaceModelEndpointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMarketplaceModelEndpointResponse],
            error_mapper=create_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMarketplaceModelEndpointErrorBody]:
        """Deletes an endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointArn}"
            ),
            path_params=[param[str]("endpointArn", endpoint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMarketplaceModelEndpointResponse, GetMarketplaceModelEndpointErrorBody]:
        """Retrieves details about a specific endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointArn}"
            ),
            path_params=[param[str]("endpointArn", endpoint_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMarketplaceModelEndpointResponse],
            error_mapper=get_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    def list_marketplace_model_endpoints(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        model_source_identifier: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMarketplaceModelEndpointsResponse, ListMarketplaceModelEndpointsErrorBody]:
        """Lists the endpoints for models from Amazon Bedrock Marketplace in your Amazon Web Services account.

        Args:
            max_results: The maximum number of results to return in a single call. If more results are available, the
                operation returns a NextToken value.
            next_token: The token for the next set of results. You receive this token from a previous
                ListMarketplaceModelEndpoints call.
            model_source_identifier: If specified, only endpoints for the given model source identifier are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints"
            ),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("modelSourceIdentifier", model_source_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMarketplaceModelEndpointsResponse],
            error_mapper=list_marketplace_model_endpoints_error_mapper,
            request_options=request_options,
        )

    def update_marketplace_model_endpoint(
        self,
        endpoint_arn: str,
        *,
        body: (
            MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint
            | MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMarketplaceModelEndpointResponse, UpdateMarketplaceModelEndpointErrorBody]:
        """Updates the configuration of an existing endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointArn}"
            ),
            path_params=[param[str]("endpointArn", endpoint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint
                    | MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateMarketplaceModelEndpointResponse],
            error_mapper=update_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )


class AsyncMarketplaceModelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_marketplace_model_endpoint(
        self,
        *,
        body: MarketplaceModelEndpointsRequest | MarketplaceModelEndpointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMarketplaceModelEndpointResponse, CreateMarketplaceModelEndpointErrorBody]:
        """Creates an endpoint for a model from Amazon Bedrock Marketplace. The endpoint is hosted by Amazon SageMaker.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MarketplaceModelEndpointsRequest | MarketplaceModelEndpointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMarketplaceModelEndpointResponse],
            error_mapper=create_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMarketplaceModelEndpointErrorBody]:
        """Deletes an endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointArn}"
            ),
            path_params=[param[str]("endpointArn", endpoint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMarketplaceModelEndpointResponse, GetMarketplaceModelEndpointErrorBody]:
        """Retrieves details about a specific endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointArn}"
            ),
            path_params=[param[str]("endpointArn", endpoint_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMarketplaceModelEndpointResponse],
            error_mapper=get_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    async def list_marketplace_model_endpoints(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        model_source_identifier: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMarketplaceModelEndpointsResponse, ListMarketplaceModelEndpointsErrorBody]:
        """Lists the endpoints for models from Amazon Bedrock Marketplace in your Amazon Web Services account.

        Args:
            max_results: The maximum number of results to return in a single call. If more results are available, the
                operation returns a NextToken value.
            next_token: The token for the next set of results. You receive this token from a previous
                ListMarketplaceModelEndpoints call.
            model_source_identifier: If specified, only endpoints for the given model source identifier are returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints"
            ),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("modelSourceIdentifier", model_source_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMarketplaceModelEndpointsResponse],
            error_mapper=list_marketplace_model_endpoints_error_mapper,
            request_options=request_options,
        )

    async def update_marketplace_model_endpoint(
        self,
        endpoint_arn: str,
        *,
        body: (
            MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint
            | MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMarketplaceModelEndpointResponse, UpdateMarketplaceModelEndpointErrorBody]:
        """Updates the configuration of an existing endpoint for a model from Amazon Bedrock Marketplace.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointArn}"
            ),
            path_params=[param[str]("endpointArn", endpoint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint
                    | MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateMarketplaceModelEndpointResponse],
            error_mapper=update_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )
