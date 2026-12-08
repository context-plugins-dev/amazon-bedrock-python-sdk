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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_custom_model_deployment_error import (
    CreateCustomModelDeploymentErrorBody,
    create_custom_model_deployment_error_mapper,
)
from ..errors.create_model_customization_job_error import (
    CreateModelCustomizationJobErrorBody,
    create_model_customization_job_error_mapper,
)
from ..errors.delete_custom_model_deployment_error import (
    DeleteCustomModelDeploymentErrorBody,
    delete_custom_model_deployment_error_mapper,
)
from ..errors.get_custom_model_deployment_error import (
    GetCustomModelDeploymentErrorBody,
    get_custom_model_deployment_error_mapper,
)
from ..errors.get_model_customization_job_error import (
    GetModelCustomizationJobErrorBody,
    get_model_customization_job_error_mapper,
)
from ..errors.list_custom_model_deployments_error import (
    ListCustomModelDeploymentsErrorBody,
    list_custom_model_deployments_error_mapper,
)
from ..errors.list_model_customization_jobs_error import (
    ListModelCustomizationJobsErrorBody,
    list_model_customization_jobs_error_mapper,
)
from ..errors.update_custom_model_deployment_error import (
    UpdateCustomModelDeploymentErrorBody,
    update_custom_model_deployment_error_mapper,
)
from ..models.create_custom_model_deployment_response import CreateCustomModelDeploymentResponse
from ..models.create_model_customization_job_response import CreateModelCustomizationJobResponse
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_equals_amazon_bedrock_model_customization_api import (
    StatusEqualsAmazonBedrockModelCustomizationApiOrStr,
)
from ..models.enums.status_equals_list_model_customization_jobs import StatusEqualsListModelCustomizationJobsOrStr
from ..models.get_custom_model_deployment_response import GetCustomModelDeploymentResponse
from ..models.get_model_customization_job_response import GetModelCustomizationJobResponse
from ..models.list_custom_model_deployments_response import ListCustomModelDeploymentsResponse
from ..models.list_model_customization_jobs_response import ListModelCustomizationJobsResponse
from ..models.model_customization_custom_model_deployments_request import (
    ModelCustomizationCustomModelDeploymentsRequest,
    ModelCustomizationCustomModelDeploymentsRequestDict,
)
from ..models.model_customization_custom_model_deployments_request_update_custom_model_deployment import (
    ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment,
    ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict,
)
from ..models.model_customization_jobs_request import ModelCustomizationJobsRequest, ModelCustomizationJobsRequestDict
from ..models.update_custom_model_deployment_response import UpdateCustomModelDeploymentResponse
from ..server.server import Server


class ModelCustomization:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ModelCustomizationWithRawResponse(client, server, auth)

    def create_custom_model_deployment(
        self,
        *,
        body: (
            ModelCustomizationCustomModelDeploymentsRequest | ModelCustomizationCustomModelDeploymentsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCustomModelDeploymentResponse:
        """Deploys a custom model for on-demand inference in Amazon Bedrock. After you deploy your custom model, you use
        the deployment's Amazon Resource Name (ARN) as the modelId parameter when you submit prompts and generate
        responses with model inference. For more information about setting up on-demand inference for custom models, see
        Set up inference for a custom model. The following actions are related to the CreateCustomModelDeployment
        operation: GetCustomModelDeployment ListCustomModelDeployments DeleteCustomModelDeployment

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
            self._with_raw_response.create_custom_model_deployment(body=body, request_options=request_options)
        )

    def create_model_customization_job(
        self,
        *,
        body: ModelCustomizationJobsRequest | ModelCustomizationJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateModelCustomizationJobResponse:
        """Creates a fine-tuning job to customize a base model. You specify the base foundation model and the location
        of the training data. After the model-customization job completes successfully, your custom model resource will
        be ready to use. Amazon Bedrock returns validation loss metrics and output generations after the job completes.
        For information on the format of training and validation data, see Prepare the datasets. Model-customization
        jobs are asynchronous and the completion time depends on the base model and the training/validation data size.
        To monitor a job, use the GetModelCustomizationJob operation to retrieve the job status. For more information,
        see Custom models in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_model_customization_job(body=body, request_options=request_options)
        )

    def delete_custom_model_deployment(
        self, custom_model_deployment_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom model deployment. This operation stops the deployment and removes it from your account.
        After deletion, the deployment ARN can no longer be used for inference requests. The following actions are
        related to the DeleteCustomModelDeployment operation: CreateCustomModelDeployment GetCustomModelDeployment
        ListCustomModelDeployments

        Args:
            custom_model_deployment_identifier: The Amazon Resource Name (ARN) or name of the custom model deployment to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_custom_model_deployment(
                custom_model_deployment_identifier, request_options=request_options
            ),
        )

    def get_custom_model_deployment(
        self, custom_model_deployment_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCustomModelDeploymentResponse:
        """Retrieves information about a custom model deployment, including its status, configuration, and metadata. Use
        this operation to monitor the deployment status and retrieve details needed for inference requests. The
        following actions are related to the GetCustomModelDeployment operation: CreateCustomModelDeployment
        ListCustomModelDeployments DeleteCustomModelDeployment

        Args:
            custom_model_deployment_identifier: The Amazon Resource Name (ARN) or name of the custom model deployment to
                retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_custom_model_deployment(
                custom_model_deployment_identifier, request_options=request_options
            ),
        )

    def get_model_customization_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetModelCustomizationJobResponse:
        """Retrieves the properties associated with a model-customization job, including the status of the job. For more
        information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            job_identifier: Identifier for the customization job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_model_customization_job(job_identifier, request_options=request_options)
        )

    def list_custom_model_deployments(
        self,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        status_equals: StatusEqualsAmazonBedrockModelCustomizationApiOrStr | None = None,
        model_arn_equals: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomModelDeploymentsResponse:
        """Lists custom model deployments in your account. You can filter the results by creation time, name, status,
        and associated model. Use this operation to manage and monitor your custom model deployments. We recommend using
        pagination to ensure that the operation returns quickly and successfully. The following actions are related to
        the ListCustomModelDeployments operation: CreateCustomModelDeployment GetCustomModelDeployment
        DeleteCustomModelDeployment

        Args:
            created_before: Filters deployments created before the specified date and time.
            created_after: Filters deployments created after the specified date and time.
            name_contains: Filters deployments whose names contain the specified string.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results. Use this token to retrieve additional results when the
                response is truncated.
            sort_by: The field to sort the results by. The only supported value is CreationTime.
            sort_order: The sort order for the results. Valid values are Ascending and Descending. Default is
                Descending.
            status_equals: Filters deployments by status. Valid values are CREATING, ACTIVE, and FAILED.
            model_arn_equals: Filters deployments by the Amazon Resource Name (ARN) of the associated custom model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_custom_model_deployments(
                created_before=created_before,
                created_after=created_after,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                status_equals=status_equals,
                model_arn_equals=model_arn_equals,
                request_options=request_options,
            ),
        )

    def list_model_customization_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsListModelCustomizationJobsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListModelCustomizationJobsResponse:
        """Returns a list of model customization jobs that you have submitted. You can filter the jobs to return based
        on one or more criteria. For more information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            creation_time_after: Return customization jobs created after the specified time.
            creation_time_before: Return customization jobs created before the specified time.
            status_equals: Return customization jobs with the specified status.
            name_contains: Return customization jobs only if the job name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of jobs.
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
            self._with_raw_response.list_model_customization_jobs(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def update_custom_model_deployment(
        self,
        custom_model_deployment_identifier: str,
        *,
        body: (
            ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment
            | ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCustomModelDeploymentResponse:
        """Updates a custom model deployment with a new custom model. This allows you to deploy updated models without
        creating new deployment endpoints.

        Args:
            custom_model_deployment_identifier: Identifier of the custom model deployment to update with the new custom
                model.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_custom_model_deployment(
                custom_model_deployment_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ModelCustomizationWithRawResponse:
        return self._with_raw_response


class AsyncModelCustomization:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncModelCustomizationWithRawResponse(client, server, auth)

    async def create_custom_model_deployment(
        self,
        *,
        body: (
            ModelCustomizationCustomModelDeploymentsRequest | ModelCustomizationCustomModelDeploymentsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCustomModelDeploymentResponse:
        """Deploys a custom model for on-demand inference in Amazon Bedrock. After you deploy your custom model, you use
        the deployment's Amazon Resource Name (ARN) as the modelId parameter when you submit prompts and generate
        responses with model inference. For more information about setting up on-demand inference for custom models, see
        Set up inference for a custom model. The following actions are related to the CreateCustomModelDeployment
        operation: GetCustomModelDeployment ListCustomModelDeployments DeleteCustomModelDeployment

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
            await self._with_raw_response.create_custom_model_deployment(body=body, request_options=request_options)
        )

    async def create_model_customization_job(
        self,
        *,
        body: ModelCustomizationJobsRequest | ModelCustomizationJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateModelCustomizationJobResponse:
        """Creates a fine-tuning job to customize a base model. You specify the base foundation model and the location
        of the training data. After the model-customization job completes successfully, your custom model resource will
        be ready to use. Amazon Bedrock returns validation loss metrics and output generations after the job completes.
        For information on the format of training and validation data, see Prepare the datasets. Model-customization
        jobs are asynchronous and the completion time depends on the base model and the training/validation data size.
        To monitor a job, use the GetModelCustomizationJob operation to retrieve the job status. For more information,
        see Custom models in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_model_customization_job(body=body, request_options=request_options)
        )

    async def delete_custom_model_deployment(
        self, custom_model_deployment_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom model deployment. This operation stops the deployment and removes it from your account.
        After deletion, the deployment ARN can no longer be used for inference requests. The following actions are
        related to the DeleteCustomModelDeployment operation: CreateCustomModelDeployment GetCustomModelDeployment
        ListCustomModelDeployments

        Args:
            custom_model_deployment_identifier: The Amazon Resource Name (ARN) or name of the custom model deployment to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_custom_model_deployment(
                custom_model_deployment_identifier, request_options=request_options
            ),
        )

    async def get_custom_model_deployment(
        self, custom_model_deployment_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCustomModelDeploymentResponse:
        """Retrieves information about a custom model deployment, including its status, configuration, and metadata. Use
        this operation to monitor the deployment status and retrieve details needed for inference requests. The
        following actions are related to the GetCustomModelDeployment operation: CreateCustomModelDeployment
        ListCustomModelDeployments DeleteCustomModelDeployment

        Args:
            custom_model_deployment_identifier: The Amazon Resource Name (ARN) or name of the custom model deployment to
                retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_custom_model_deployment(
                custom_model_deployment_identifier, request_options=request_options
            ),
        )

    async def get_model_customization_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetModelCustomizationJobResponse:
        """Retrieves the properties associated with a model-customization job, including the status of the job. For more
        information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            job_identifier: Identifier for the customization job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_model_customization_job(job_identifier, request_options=request_options)
        )

    async def list_custom_model_deployments(
        self,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        status_equals: StatusEqualsAmazonBedrockModelCustomizationApiOrStr | None = None,
        model_arn_equals: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomModelDeploymentsResponse:
        """Lists custom model deployments in your account. You can filter the results by creation time, name, status,
        and associated model. Use this operation to manage and monitor your custom model deployments. We recommend using
        pagination to ensure that the operation returns quickly and successfully. The following actions are related to
        the ListCustomModelDeployments operation: CreateCustomModelDeployment GetCustomModelDeployment
        DeleteCustomModelDeployment

        Args:
            created_before: Filters deployments created before the specified date and time.
            created_after: Filters deployments created after the specified date and time.
            name_contains: Filters deployments whose names contain the specified string.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results. Use this token to retrieve additional results when the
                response is truncated.
            sort_by: The field to sort the results by. The only supported value is CreationTime.
            sort_order: The sort order for the results. Valid values are Ascending and Descending. Default is
                Descending.
            status_equals: Filters deployments by status. Valid values are CREATING, ACTIVE, and FAILED.
            model_arn_equals: Filters deployments by the Amazon Resource Name (ARN) of the associated custom model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_custom_model_deployments(
                created_before=created_before,
                created_after=created_after,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                status_equals=status_equals,
                model_arn_equals=model_arn_equals,
                request_options=request_options,
            ),
        )

    async def list_model_customization_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsListModelCustomizationJobsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListModelCustomizationJobsResponse:
        """Returns a list of model customization jobs that you have submitted. You can filter the jobs to return based
        on one or more criteria. For more information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            creation_time_after: Return customization jobs created after the specified time.
            creation_time_before: Return customization jobs created before the specified time.
            status_equals: Return customization jobs with the specified status.
            name_contains: Return customization jobs only if the job name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of jobs.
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
            await self._with_raw_response.list_model_customization_jobs(
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                status_equals=status_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def update_custom_model_deployment(
        self,
        custom_model_deployment_identifier: str,
        *,
        body: (
            ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment
            | ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCustomModelDeploymentResponse:
        """Updates a custom model deployment with a new custom model. This allows you to deploy updated models without
        creating new deployment endpoints.

        Args:
            custom_model_deployment_identifier: Identifier of the custom model deployment to update with the new custom
                model.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_custom_model_deployment(
                custom_model_deployment_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncModelCustomizationWithRawResponse:
        return self._with_raw_response


class ModelCustomizationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_custom_model_deployment(
        self,
        *,
        body: (
            ModelCustomizationCustomModelDeploymentsRequest | ModelCustomizationCustomModelDeploymentsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomModelDeploymentResponse, CreateCustomModelDeploymentErrorBody]:
        """Deploys a custom model for on-demand inference in Amazon Bedrock. After you deploy your custom model, you use
        the deployment's Amazon Resource Name (ARN) as the modelId parameter when you submit prompts and generate
        responses with model inference. For more information about setting up on-demand inference for custom models, see
        Set up inference for a custom model. The following actions are related to the CreateCustomModelDeployment
        operation: GetCustomModelDeployment ListCustomModelDeployments DeleteCustomModelDeployment

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ModelCustomizationCustomModelDeploymentsRequest
                    | ModelCustomizationCustomModelDeploymentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCustomModelDeploymentResponse],
            error_mapper=create_custom_model_deployment_error_mapper,
            request_options=request_options,
        )

    def create_model_customization_job(
        self,
        *,
        body: ModelCustomizationJobsRequest | ModelCustomizationJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelCustomizationJobResponse, CreateModelCustomizationJobErrorBody]:
        """Creates a fine-tuning job to customize a base model. You specify the base foundation model and the location
        of the training data. After the model-customization job completes successfully, your custom model resource will
        be ready to use. Amazon Bedrock returns validation loss metrics and output generations after the job completes.
        For information on the format of training and validation data, see Prepare the datasets. Model-customization
        jobs are asynchronous and the completion time depends on the base model and the training/validation data size.
        To monitor a job, use the GetModelCustomizationJob operation to retrieve the job status. For more information,
        see Custom models in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization-jobs"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelCustomizationJobsRequest | ModelCustomizationJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateModelCustomizationJobResponse],
            error_mapper=create_model_customization_job_error_mapper,
            request_options=request_options,
        )

    def delete_custom_model_deployment(
        self, custom_model_deployment_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomModelDeploymentErrorBody]:
        """Deletes a custom model deployment. This operation stops the deployment and removes it from your account.
        After deletion, the deployment ARN can no longer be used for inference requests. The following actions are
        related to the DeleteCustomModelDeployment operation: CreateCustomModelDeployment GetCustomModelDeployment
        ListCustomModelDeployments

        Args:
            custom_model_deployment_identifier: The Amazon Resource Name (ARN) or name of the custom model deployment to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments/{customModelDeploymentIdentifier}"
            ),
            path_params=[param[str]("customModelDeploymentIdentifier", custom_model_deployment_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_custom_model_deployment_error_mapper,
            request_options=request_options,
        )

    def get_custom_model_deployment(
        self, custom_model_deployment_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomModelDeploymentResponse, GetCustomModelDeploymentErrorBody]:
        """Retrieves information about a custom model deployment, including its status, configuration, and metadata. Use
        this operation to monitor the deployment status and retrieve details needed for inference requests. The
        following actions are related to the GetCustomModelDeployment operation: CreateCustomModelDeployment
        ListCustomModelDeployments DeleteCustomModelDeployment

        Args:
            custom_model_deployment_identifier: The Amazon Resource Name (ARN) or name of the custom model deployment to
                retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments/{customModelDeploymentIdentifier}"
            ),
            path_params=[param[str]("customModelDeploymentIdentifier", custom_model_deployment_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCustomModelDeploymentResponse],
            error_mapper=get_custom_model_deployment_error_mapper,
            request_options=request_options,
        )

    def get_model_customization_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelCustomizationJobResponse, GetModelCustomizationJobErrorBody]:
        """Retrieves the properties associated with a model-customization job, including the status of the job. For more
        information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            job_identifier: Identifier for the customization job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization-jobs/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetModelCustomizationJobResponse],
            error_mapper=get_model_customization_job_error_mapper,
            request_options=request_options,
        )

    def list_custom_model_deployments(
        self,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        status_equals: StatusEqualsAmazonBedrockModelCustomizationApiOrStr | None = None,
        model_arn_equals: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomModelDeploymentsResponse, ListCustomModelDeploymentsErrorBody]:
        """Lists custom model deployments in your account. You can filter the results by creation time, name, status,
        and associated model. Use this operation to manage and monitor your custom model deployments. We recommend using
        pagination to ensure that the operation returns quickly and successfully. The following actions are related to
        the ListCustomModelDeployments operation: CreateCustomModelDeployment GetCustomModelDeployment
        DeleteCustomModelDeployment

        Args:
            created_before: Filters deployments created before the specified date and time.
            created_after: Filters deployments created after the specified date and time.
            name_contains: Filters deployments whose names contain the specified string.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results. Use this token to retrieve additional results when the
                response is truncated.
            sort_by: The field to sort the results by. The only supported value is CreationTime.
            sort_order: The sort order for the results. Valid values are Ascending and Descending. Default is
                Descending.
            status_equals: Filters deployments by status. Valid values are CREATING, ACTIVE, and FAILED.
            model_arn_equals: Filters deployments by the Amazon Resource Name (ARN) of the associated custom model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments"
            ),
            query_params=[
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[StatusEqualsAmazonBedrockModelCustomizationApiOrStr | None]("statusEquals", status_equals),
                param[str | None]("modelArnEquals", model_arn_equals),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomModelDeploymentsResponse],
            error_mapper=list_custom_model_deployments_error_mapper,
            request_options=request_options,
        )

    def list_model_customization_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsListModelCustomizationJobsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListModelCustomizationJobsResponse, ListModelCustomizationJobsErrorBody]:
        """Returns a list of model customization jobs that you have submitted. You can filter the jobs to return based
        on one or more criteria. For more information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            creation_time_after: Return customization jobs created after the specified time.
            creation_time_before: Return customization jobs created before the specified time.
            status_equals: Return customization jobs with the specified status.
            name_contains: Return customization jobs only if the job name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of jobs.
            sort_order: The sort order of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization-jobs"
            ),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsListModelCustomizationJobsOrStr | None]("statusEquals", status_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListModelCustomizationJobsResponse],
            error_mapper=list_model_customization_jobs_error_mapper,
            request_options=request_options,
        )

    def update_custom_model_deployment(
        self,
        custom_model_deployment_identifier: str,
        *,
        body: (
            ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment
            | ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCustomModelDeploymentResponse, UpdateCustomModelDeploymentErrorBody]:
        """Updates a custom model deployment with a new custom model. This allows you to deploy updated models without
        creating new deployment endpoints.

        Args:
            custom_model_deployment_identifier: Identifier of the custom model deployment to update with the new custom
                model.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments/{customModelDeploymentIdentifier}"
            ),
            path_params=[param[str]("customModelDeploymentIdentifier", custom_model_deployment_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment
                    | ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCustomModelDeploymentResponse],
            error_mapper=update_custom_model_deployment_error_mapper,
            request_options=request_options,
        )


class AsyncModelCustomizationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_custom_model_deployment(
        self,
        *,
        body: (
            ModelCustomizationCustomModelDeploymentsRequest | ModelCustomizationCustomModelDeploymentsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomModelDeploymentResponse, CreateCustomModelDeploymentErrorBody]:
        """Deploys a custom model for on-demand inference in Amazon Bedrock. After you deploy your custom model, you use
        the deployment's Amazon Resource Name (ARN) as the modelId parameter when you submit prompts and generate
        responses with model inference. For more information about setting up on-demand inference for custom models, see
        Set up inference for a custom model. The following actions are related to the CreateCustomModelDeployment
        operation: GetCustomModelDeployment ListCustomModelDeployments DeleteCustomModelDeployment

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ModelCustomizationCustomModelDeploymentsRequest
                    | ModelCustomizationCustomModelDeploymentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCustomModelDeploymentResponse],
            error_mapper=create_custom_model_deployment_error_mapper,
            request_options=request_options,
        )

    async def create_model_customization_job(
        self,
        *,
        body: ModelCustomizationJobsRequest | ModelCustomizationJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelCustomizationJobResponse, CreateModelCustomizationJobErrorBody]:
        """Creates a fine-tuning job to customize a base model. You specify the base foundation model and the location
        of the training data. After the model-customization job completes successfully, your custom model resource will
        be ready to use. Amazon Bedrock returns validation loss metrics and output generations after the job completes.
        For information on the format of training and validation data, see Prepare the datasets. Model-customization
        jobs are asynchronous and the completion time depends on the base model and the training/validation data size.
        To monitor a job, use the GetModelCustomizationJob operation to retrieve the job status. For more information,
        see Custom models in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization-jobs"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelCustomizationJobsRequest | ModelCustomizationJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateModelCustomizationJobResponse],
            error_mapper=create_model_customization_job_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_model_deployment(
        self, custom_model_deployment_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomModelDeploymentErrorBody]:
        """Deletes a custom model deployment. This operation stops the deployment and removes it from your account.
        After deletion, the deployment ARN can no longer be used for inference requests. The following actions are
        related to the DeleteCustomModelDeployment operation: CreateCustomModelDeployment GetCustomModelDeployment
        ListCustomModelDeployments

        Args:
            custom_model_deployment_identifier: The Amazon Resource Name (ARN) or name of the custom model deployment to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments/{customModelDeploymentIdentifier}"
            ),
            path_params=[param[str]("customModelDeploymentIdentifier", custom_model_deployment_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_custom_model_deployment_error_mapper,
            request_options=request_options,
        )

    async def get_custom_model_deployment(
        self, custom_model_deployment_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomModelDeploymentResponse, GetCustomModelDeploymentErrorBody]:
        """Retrieves information about a custom model deployment, including its status, configuration, and metadata. Use
        this operation to monitor the deployment status and retrieve details needed for inference requests. The
        following actions are related to the GetCustomModelDeployment operation: CreateCustomModelDeployment
        ListCustomModelDeployments DeleteCustomModelDeployment

        Args:
            custom_model_deployment_identifier: The Amazon Resource Name (ARN) or name of the custom model deployment to
                retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments/{customModelDeploymentIdentifier}"
            ),
            path_params=[param[str]("customModelDeploymentIdentifier", custom_model_deployment_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCustomModelDeploymentResponse],
            error_mapper=get_custom_model_deployment_error_mapper,
            request_options=request_options,
        )

    async def get_model_customization_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelCustomizationJobResponse, GetModelCustomizationJobErrorBody]:
        """Retrieves the properties associated with a model-customization job, including the status of the job. For more
        information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            job_identifier: Identifier for the customization job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization-jobs/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetModelCustomizationJobResponse],
            error_mapper=get_model_customization_job_error_mapper,
            request_options=request_options,
        )

    async def list_custom_model_deployments(
        self,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        status_equals: StatusEqualsAmazonBedrockModelCustomizationApiOrStr | None = None,
        model_arn_equals: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomModelDeploymentsResponse, ListCustomModelDeploymentsErrorBody]:
        """Lists custom model deployments in your account. You can filter the results by creation time, name, status,
        and associated model. Use this operation to manage and monitor your custom model deployments. We recommend using
        pagination to ensure that the operation returns quickly and successfully. The following actions are related to
        the ListCustomModelDeployments operation: CreateCustomModelDeployment GetCustomModelDeployment
        DeleteCustomModelDeployment

        Args:
            created_before: Filters deployments created before the specified date and time.
            created_after: Filters deployments created after the specified date and time.
            name_contains: Filters deployments whose names contain the specified string.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results. Use this token to retrieve additional results when the
                response is truncated.
            sort_by: The field to sort the results by. The only supported value is CreationTime.
            sort_order: The sort order for the results. Valid values are Ascending and Descending. Default is
                Descending.
            status_equals: Filters deployments by status. Valid values are CREATING, ACTIVE, and FAILED.
            model_arn_equals: Filters deployments by the Amazon Resource Name (ARN) of the associated custom model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments"
            ),
            query_params=[
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[StatusEqualsAmazonBedrockModelCustomizationApiOrStr | None]("statusEquals", status_equals),
                param[str | None]("modelArnEquals", model_arn_equals),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomModelDeploymentsResponse],
            error_mapper=list_custom_model_deployments_error_mapper,
            request_options=request_options,
        )

    async def list_model_customization_jobs(
        self,
        *,
        creation_time_after: RFC3339DateTime | None = None,
        creation_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsListModelCustomizationJobsOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListModelCustomizationJobsResponse, ListModelCustomizationJobsErrorBody]:
        """Returns a list of model customization jobs that you have submitted. You can filter the jobs to return based
        on one or more criteria. For more information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            creation_time_after: Return customization jobs created after the specified time.
            creation_time_before: Return customization jobs created before the specified time.
            status_equals: Return customization jobs with the specified status.
            name_contains: Return customization jobs only if the job name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of jobs.
            sort_order: The sort order of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization-jobs"
            ),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[StatusEqualsListModelCustomizationJobsOrStr | None]("statusEquals", status_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListModelCustomizationJobsResponse],
            error_mapper=list_model_customization_jobs_error_mapper,
            request_options=request_options,
        )

    async def update_custom_model_deployment(
        self,
        custom_model_deployment_identifier: str,
        *,
        body: (
            ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment
            | ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCustomModelDeploymentResponse, UpdateCustomModelDeploymentErrorBody]:
        """Updates a custom model deployment with a new custom model. This allows you to deploy updated models without
        creating new deployment endpoints.

        Args:
            custom_model_deployment_identifier: Identifier of the custom model deployment to update with the new custom
                model.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-customization/custom-model-deployments/{customModelDeploymentIdentifier}"
            ),
            path_params=[param[str]("customModelDeploymentIdentifier", custom_model_deployment_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeployment
                    | ModelCustomizationCustomModelDeploymentsRequestUpdateCustomModelDeploymentDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCustomModelDeploymentResponse],
            error_mapper=update_custom_model_deployment_error_mapper,
            request_options=request_options,
        )
