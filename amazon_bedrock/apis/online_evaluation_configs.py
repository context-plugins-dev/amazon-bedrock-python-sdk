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
from ..errors.create_online_evaluation_config_error import (
    CreateOnlineEvaluationConfigErrorBody,
    create_online_evaluation_config_error_mapper,
)
from ..errors.delete_online_evaluation_config_error import (
    DeleteOnlineEvaluationConfigErrorBody,
    delete_online_evaluation_config_error_mapper,
)
from ..errors.get_online_evaluation_config_error import (
    GetOnlineEvaluationConfigErrorBody,
    get_online_evaluation_config_error_mapper,
)
from ..errors.list_online_evaluation_configs_error import (
    ListOnlineEvaluationConfigsErrorBody,
    list_online_evaluation_configs_error_mapper,
)
from ..errors.update_online_evaluation_config_error import (
    UpdateOnlineEvaluationConfigErrorBody,
    update_online_evaluation_config_error_mapper,
)
from ..models.create_online_evaluation_config_response import CreateOnlineEvaluationConfigResponse
from ..models.delete_online_evaluation_config_response import DeleteOnlineEvaluationConfigResponse
from ..models.get_online_evaluation_config_response import GetOnlineEvaluationConfigResponse
from ..models.list_online_evaluation_configs_response import ListOnlineEvaluationConfigsResponse
from ..models.online_evaluation_configs_create_request import (
    OnlineEvaluationConfigsCreateRequest,
    OnlineEvaluationConfigsCreateRequestDict,
)
from ..models.online_evaluation_configs_request import (
    OnlineEvaluationConfigsRequest,
    OnlineEvaluationConfigsRequestDict,
)
from ..models.update_online_evaluation_config_response import UpdateOnlineEvaluationConfigResponse
from ..server.server import Server


class OnlineEvaluationConfigs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OnlineEvaluationConfigsWithRawResponse(client, server, auth)

    def create_online_evaluation_config(
        self,
        *,
        body: OnlineEvaluationConfigsCreateRequest | OnlineEvaluationConfigsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateOnlineEvaluationConfigResponse:
        """Creates an online evaluation configuration for continuous monitoring of agent performance. Online evaluation
        automatically samples live traffic from CloudWatch logs at specified rates and applies evaluators to assess
        agent quality in production.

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
        return unwrap(
            self._with_raw_response.create_online_evaluation_config(body=body, request_options=request_options)
        )

    def delete_online_evaluation_config(
        self, online_evaluation_config_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteOnlineEvaluationConfigResponse:
        """Deletes an online evaluation configuration and stops any ongoing evaluation processes associated with it.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to delete.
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
            self._with_raw_response.delete_online_evaluation_config(
                online_evaluation_config_id, request_options=request_options
            ),
        )

    def get_online_evaluation_config(
        self, online_evaluation_config_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetOnlineEvaluationConfigResponse:
        """Retrieves detailed information about an online evaluation configuration, including its rules, data sources,
        evaluators, and execution status.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_online_evaluation_config(
                online_evaluation_config_id, request_options=request_options
            ),
        )

    def list_online_evaluation_configs(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOnlineEvaluationConfigsResponse:
        """Lists all online evaluation configurations in the account, providing summary information about each
        configuration's status and settings.

        Args:
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of online evaluation configurations to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_online_evaluation_configs(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_online_evaluation_config(
        self,
        online_evaluation_config_id: str,
        *,
        body: OnlineEvaluationConfigsRequest | OnlineEvaluationConfigsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateOnlineEvaluationConfigResponse:
        """Updates an online evaluation configuration's settings, including rules, data sources, evaluators, and
        execution status. Changes take effect immediately for ongoing evaluations.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to update.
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
            self._with_raw_response.update_online_evaluation_config(
                online_evaluation_config_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OnlineEvaluationConfigsWithRawResponse:
        return self._with_raw_response


class AsyncOnlineEvaluationConfigs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOnlineEvaluationConfigsWithRawResponse(client, server, auth)

    async def create_online_evaluation_config(
        self,
        *,
        body: OnlineEvaluationConfigsCreateRequest | OnlineEvaluationConfigsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateOnlineEvaluationConfigResponse:
        """Creates an online evaluation configuration for continuous monitoring of agent performance. Online evaluation
        automatically samples live traffic from CloudWatch logs at specified rates and applies evaluators to assess
        agent quality in production.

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
        return unwrap(
            await self._with_raw_response.create_online_evaluation_config(body=body, request_options=request_options)
        )

    async def delete_online_evaluation_config(
        self, online_evaluation_config_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteOnlineEvaluationConfigResponse:
        """Deletes an online evaluation configuration and stops any ongoing evaluation processes associated with it.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to delete.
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
            await self._with_raw_response.delete_online_evaluation_config(
                online_evaluation_config_id, request_options=request_options
            ),
        )

    async def get_online_evaluation_config(
        self, online_evaluation_config_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetOnlineEvaluationConfigResponse:
        """Retrieves detailed information about an online evaluation configuration, including its rules, data sources,
        evaluators, and execution status.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_online_evaluation_config(
                online_evaluation_config_id, request_options=request_options
            ),
        )

    async def list_online_evaluation_configs(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOnlineEvaluationConfigsResponse:
        """Lists all online evaluation configurations in the account, providing summary information about each
        configuration's status and settings.

        Args:
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of online evaluation configurations to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_online_evaluation_configs(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_online_evaluation_config(
        self,
        online_evaluation_config_id: str,
        *,
        body: OnlineEvaluationConfigsRequest | OnlineEvaluationConfigsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateOnlineEvaluationConfigResponse:
        """Updates an online evaluation configuration's settings, including rules, data sources, evaluators, and
        execution status. Changes take effect immediately for ongoing evaluations.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to update.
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
            await self._with_raw_response.update_online_evaluation_config(
                online_evaluation_config_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOnlineEvaluationConfigsWithRawResponse:
        return self._with_raw_response


class OnlineEvaluationConfigsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_online_evaluation_config(
        self,
        *,
        body: OnlineEvaluationConfigsCreateRequest | OnlineEvaluationConfigsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateOnlineEvaluationConfigResponse, CreateOnlineEvaluationConfigErrorBody]:
        """Creates an online evaluation configuration for continuous monitoring of agent performance. Online evaluation
        automatically samples live traffic from CloudWatch logs at specified rates and applies evaluators to assess
        agent quality in production.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/online-evaluation-configs/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OnlineEvaluationConfigsCreateRequest | OnlineEvaluationConfigsCreateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateOnlineEvaluationConfigResponse],
            error_mapper=create_online_evaluation_config_error_mapper,
            request_options=request_options,
        )

    def delete_online_evaluation_config(
        self, online_evaluation_config_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteOnlineEvaluationConfigResponse, DeleteOnlineEvaluationConfigErrorBody]:
        """Deletes an online evaluation configuration and stops any ongoing evaluation processes associated with it.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/online-evaluation-configs/{onlineEvaluationConfigId}"
            ),
            path_params=[param[str]("onlineEvaluationConfigId", online_evaluation_config_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteOnlineEvaluationConfigResponse],
            error_mapper=delete_online_evaluation_config_error_mapper,
            request_options=request_options,
        )

    def get_online_evaluation_config(
        self, online_evaluation_config_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetOnlineEvaluationConfigResponse, GetOnlineEvaluationConfigErrorBody]:
        """Retrieves detailed information about an online evaluation configuration, including its rules, data sources,
        evaluators, and execution status.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/online-evaluation-configs/{onlineEvaluationConfigId}"
            ),
            path_params=[param[str]("onlineEvaluationConfigId", online_evaluation_config_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetOnlineEvaluationConfigResponse],
            error_mapper=get_online_evaluation_config_error_mapper,
            request_options=request_options,
        )

    def list_online_evaluation_configs(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOnlineEvaluationConfigsResponse, ListOnlineEvaluationConfigsErrorBody]:
        """Lists all online evaluation configurations in the account, providing summary information about each
        configuration's status and settings.

        Args:
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of online evaluation configurations to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/online-evaluation-configs"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOnlineEvaluationConfigsResponse],
            error_mapper=list_online_evaluation_configs_error_mapper,
            request_options=request_options,
        )

    def update_online_evaluation_config(
        self,
        online_evaluation_config_id: str,
        *,
        body: OnlineEvaluationConfigsRequest | OnlineEvaluationConfigsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateOnlineEvaluationConfigResponse, UpdateOnlineEvaluationConfigErrorBody]:
        """Updates an online evaluation configuration's settings, including rules, data sources, evaluators, and
        execution status. Changes take effect immediately for ongoing evaluations.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/online-evaluation-configs/{onlineEvaluationConfigId}"
            ),
            path_params=[param[str]("onlineEvaluationConfigId", online_evaluation_config_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OnlineEvaluationConfigsRequest | OnlineEvaluationConfigsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateOnlineEvaluationConfigResponse],
            error_mapper=update_online_evaluation_config_error_mapper,
            request_options=request_options,
        )


class AsyncOnlineEvaluationConfigsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_online_evaluation_config(
        self,
        *,
        body: OnlineEvaluationConfigsCreateRequest | OnlineEvaluationConfigsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateOnlineEvaluationConfigResponse, CreateOnlineEvaluationConfigErrorBody]:
        """Creates an online evaluation configuration for continuous monitoring of agent performance. Online evaluation
        automatically samples live traffic from CloudWatch logs at specified rates and applies evaluators to assess
        agent quality in production.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/online-evaluation-configs/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OnlineEvaluationConfigsCreateRequest | OnlineEvaluationConfigsCreateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateOnlineEvaluationConfigResponse],
            error_mapper=create_online_evaluation_config_error_mapper,
            request_options=request_options,
        )

    async def delete_online_evaluation_config(
        self, online_evaluation_config_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteOnlineEvaluationConfigResponse, DeleteOnlineEvaluationConfigErrorBody]:
        """Deletes an online evaluation configuration and stops any ongoing evaluation processes associated with it.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/online-evaluation-configs/{onlineEvaluationConfigId}"
            ),
            path_params=[param[str]("onlineEvaluationConfigId", online_evaluation_config_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteOnlineEvaluationConfigResponse],
            error_mapper=delete_online_evaluation_config_error_mapper,
            request_options=request_options,
        )

    async def get_online_evaluation_config(
        self, online_evaluation_config_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetOnlineEvaluationConfigResponse, GetOnlineEvaluationConfigErrorBody]:
        """Retrieves detailed information about an online evaluation configuration, including its rules, data sources,
        evaluators, and execution status.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/online-evaluation-configs/{onlineEvaluationConfigId}"
            ),
            path_params=[param[str]("onlineEvaluationConfigId", online_evaluation_config_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetOnlineEvaluationConfigResponse],
            error_mapper=get_online_evaluation_config_error_mapper,
            request_options=request_options,
        )

    async def list_online_evaluation_configs(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOnlineEvaluationConfigsResponse, ListOnlineEvaluationConfigsErrorBody]:
        """Lists all online evaluation configurations in the account, providing summary information about each
        configuration's status and settings.

        Args:
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of online evaluation configurations to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/online-evaluation-configs"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOnlineEvaluationConfigsResponse],
            error_mapper=list_online_evaluation_configs_error_mapper,
            request_options=request_options,
        )

    async def update_online_evaluation_config(
        self,
        online_evaluation_config_id: str,
        *,
        body: OnlineEvaluationConfigsRequest | OnlineEvaluationConfigsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateOnlineEvaluationConfigResponse, UpdateOnlineEvaluationConfigErrorBody]:
        """Updates an online evaluation configuration's settings, including rules, data sources, evaluators, and
        execution status. Changes take effect immediately for ongoing evaluations.

        Args:
            online_evaluation_config_id: The unique identifier of the online evaluation configuration to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/online-evaluation-configs/{onlineEvaluationConfigId}"
            ),
            path_params=[param[str]("onlineEvaluationConfigId", online_evaluation_config_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OnlineEvaluationConfigsRequest | OnlineEvaluationConfigsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateOnlineEvaluationConfigResponse],
            error_mapper=update_online_evaluation_config_error_mapper,
            request_options=request_options,
        )
