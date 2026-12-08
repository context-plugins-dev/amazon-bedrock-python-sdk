from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_provisioned_model_throughput2_error import (
    CreateProvisionedModelThroughput2ErrorBody,
    create_provisioned_model_throughput2_error_mapper,
)
from ..errors.list_provisioned_model_throughputs2_error import (
    ListProvisionedModelThroughputs2ErrorBody,
    list_provisioned_model_throughputs2_error_mapper,
)
from ..models.create_provisioned_model_throughput_response import CreateProvisionedModelThroughputResponse
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_equals_amazon_bedrock_provisioned_model_throughput_api import (
    StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr,
)
from ..models.list_provisioned_model_throughputs_response import ListProvisionedModelThroughputsResponse
from ..models.provisioned_model_throughput_request import (
    ProvisionedModelThroughputRequest,
    ProvisionedModelThroughputRequestDict,
)
from ..server.server import Server


class ProvisionedThroughput:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProvisionedThroughputWithRawResponse(client, server, auth)

    def create_provisioned_model_throughput2(
        self,
        *,
        body: ProvisionedModelThroughputRequest | ProvisionedModelThroughputRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProvisionedModelThroughputResponse:
        """Creates dedicated throughput for a base or custom model with the model units and for the duration that you
        specify. For pricing details, see Amazon Bedrock Pricing. For more information, see Provisioned Throughput in
        the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException; TooManyTagsException; ValidationException ThrottlingException ``error``
                is ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_provisioned_model_throughput2(body=body, request_options=request_options)
        )

    def list_provisioned_model_throughputs2(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr | None = None,
        model_arn_equals: str | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProvisionedModelThroughputsResponse:
        """Lists the Provisioned Throughputs in the account. For more information, see Provisioned Throughput in the
        Amazon Bedrock User Guide.

        Args:
            creation_time_after: A filter that returns Provisioned Throughputs created after the specified time.
            creation_time_before: A filter that returns Provisioned Throughputs created before the specified time.
            status_equals: A filter that returns Provisioned Throughputs if their statuses matches the value that you
                specify.
            model_arn_equals: A filter that returns Provisioned Throughputs whose model Amazon Resource Name (ARN) is
                equal to the value that you specify.
            name_contains: A filter that returns Provisioned Throughputs if their name contains the expression that you
                specify.
            max_results: THe maximum number of results to return in the response. If there are more results than the
                number you specified, the response returns a nextToken value. To see the next batch of results, send the
                nextToken value in another list request.
            next_token: If there are more results than the number you specified in the maxResults field, the response
                returns a nextToken value. To see the next batch of results, specify the nextToken value in this field.
            sort_by: The field by which to sort the returned list of Provisioned Throughputs.
            sort_order: The sort order of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_provisioned_model_throughputs2(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                model_arn_equals=model_arn_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ProvisionedThroughputWithRawResponse:
        return self._with_raw_response


class AsyncProvisionedThroughput:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProvisionedThroughputWithRawResponse(client, server, auth)

    async def create_provisioned_model_throughput2(
        self,
        *,
        body: ProvisionedModelThroughputRequest | ProvisionedModelThroughputRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProvisionedModelThroughputResponse:
        """Creates dedicated throughput for a base or custom model with the model units and for the duration that you
        specify. For pricing details, see Amazon Bedrock Pricing. For more information, see Provisioned Throughput in
        the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException; TooManyTagsException; ValidationException ThrottlingException ``error``
                is ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_provisioned_model_throughput2(
                body=body, request_options=request_options
            ),
        )

    async def list_provisioned_model_throughputs2(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr | None = None,
        model_arn_equals: str | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProvisionedModelThroughputsResponse:
        """Lists the Provisioned Throughputs in the account. For more information, see Provisioned Throughput in the
        Amazon Bedrock User Guide.

        Args:
            creation_time_after: A filter that returns Provisioned Throughputs created after the specified time.
            creation_time_before: A filter that returns Provisioned Throughputs created before the specified time.
            status_equals: A filter that returns Provisioned Throughputs if their statuses matches the value that you
                specify.
            model_arn_equals: A filter that returns Provisioned Throughputs whose model Amazon Resource Name (ARN) is
                equal to the value that you specify.
            name_contains: A filter that returns Provisioned Throughputs if their name contains the expression that you
                specify.
            max_results: THe maximum number of results to return in the response. If there are more results than the
                number you specified, the response returns a nextToken value. To see the next batch of results, send the
                nextToken value in another list request.
            next_token: If there are more results than the number you specified in the maxResults field, the response
                returns a nextToken value. To see the next batch of results, specify the nextToken value in this field.
            sort_by: The field by which to sort the returned list of Provisioned Throughputs.
            sort_order: The sort order of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_provisioned_model_throughputs2(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                model_arn_equals=model_arn_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProvisionedThroughputWithRawResponse:
        return self._with_raw_response


class ProvisionedThroughputWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_provisioned_model_throughput2(
        self,
        *,
        body: ProvisionedModelThroughputRequest | ProvisionedModelThroughputRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisionedModelThroughputResponse, CreateProvisionedModelThroughput2ErrorBody]:
        """Creates dedicated throughput for a base or custom model with the model units and for the duration that you
        specify. For pricing details, see Amazon Bedrock Pricing. For more information, see Provisioned Throughput in
        the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/provisioned-model-throughput"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProvisionedModelThroughputRequest | ProvisionedModelThroughputRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProvisionedModelThroughputResponse],
            error_mapper=create_provisioned_model_throughput2_error_mapper,
            request_options=request_options,
        )

    def list_provisioned_model_throughputs2(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr | None = None,
        model_arn_equals: str | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProvisionedModelThroughputsResponse, ListProvisionedModelThroughputs2ErrorBody]:
        """Lists the Provisioned Throughputs in the account. For more information, see Provisioned Throughput in the
        Amazon Bedrock User Guide.

        Args:
            creation_time_after: A filter that returns Provisioned Throughputs created after the specified time.
            creation_time_before: A filter that returns Provisioned Throughputs created before the specified time.
            status_equals: A filter that returns Provisioned Throughputs if their statuses matches the value that you
                specify.
            model_arn_equals: A filter that returns Provisioned Throughputs whose model Amazon Resource Name (ARN) is
                equal to the value that you specify.
            name_contains: A filter that returns Provisioned Throughputs if their name contains the expression that you
                specify.
            max_results: THe maximum number of results to return in the response. If there are more results than the
                number you specified, the response returns a nextToken value. To see the next batch of results, send the
                nextToken value in another list request.
            next_token: If there are more results than the number you specified in the maxResults field, the response
                returns a nextToken value. To see the next batch of results, specify the nextToken value in this field.
            sort_by: The field by which to sort the returned list of Provisioned Throughputs.
            sort_order: The sort order of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/provisioned-model-throughputs"
            ),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr | None](
                    "statusEquals", status_equals
                ),
                param[str | None]("modelArnEquals", model_arn_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProvisionedModelThroughputsResponse],
            error_mapper=list_provisioned_model_throughputs2_error_mapper,
            request_options=request_options,
        )


class AsyncProvisionedThroughputWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_provisioned_model_throughput2(
        self,
        *,
        body: ProvisionedModelThroughputRequest | ProvisionedModelThroughputRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisionedModelThroughputResponse, CreateProvisionedModelThroughput2ErrorBody]:
        """Creates dedicated throughput for a base or custom model with the model units and for the duration that you
        specify. For pricing details, see Amazon Bedrock Pricing. For more information, see Provisioned Throughput in
        the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/provisioned-model-throughput"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProvisionedModelThroughputRequest | ProvisionedModelThroughputRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProvisionedModelThroughputResponse],
            error_mapper=create_provisioned_model_throughput2_error_mapper,
            request_options=request_options,
        )

    async def list_provisioned_model_throughputs2(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr | None = None,
        model_arn_equals: str | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProvisionedModelThroughputsResponse, ListProvisionedModelThroughputs2ErrorBody]:
        """Lists the Provisioned Throughputs in the account. For more information, see Provisioned Throughput in the
        Amazon Bedrock User Guide.

        Args:
            creation_time_after: A filter that returns Provisioned Throughputs created after the specified time.
            creation_time_before: A filter that returns Provisioned Throughputs created before the specified time.
            status_equals: A filter that returns Provisioned Throughputs if their statuses matches the value that you
                specify.
            model_arn_equals: A filter that returns Provisioned Throughputs whose model Amazon Resource Name (ARN) is
                equal to the value that you specify.
            name_contains: A filter that returns Provisioned Throughputs if their name contains the expression that you
                specify.
            max_results: THe maximum number of results to return in the response. If there are more results than the
                number you specified, the response returns a nextToken value. To see the next batch of results, send the
                nextToken value in another list request.
            next_token: If there are more results than the number you specified in the maxResults field, the response
                returns a nextToken value. To see the next batch of results, specify the nextToken value in this field.
            sort_by: The field by which to sort the returned list of Provisioned Throughputs.
            sort_order: The sort order of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/provisioned-model-throughputs"
            ),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr | None](
                    "statusEquals", status_equals
                ),
                param[str | None]("modelArnEquals", model_arn_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProvisionedModelThroughputsResponse],
            error_mapper=list_provisioned_model_throughputs2_error_mapper,
            request_options=request_options,
        )
