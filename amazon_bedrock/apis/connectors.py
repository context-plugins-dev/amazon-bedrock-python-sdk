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
from ..errors.create_payment_connector_error import (
    CreatePaymentConnectorErrorBody,
    create_payment_connector_error_mapper,
)
from ..errors.delete_payment_connector_error import (
    DeletePaymentConnectorErrorBody,
    delete_payment_connector_error_mapper,
)
from ..errors.get_payment_connector_error import GetPaymentConnectorErrorBody, get_payment_connector_error_mapper
from ..errors.update_payment_connector_error import (
    UpdatePaymentConnectorErrorBody,
    update_payment_connector_error_mapper,
)
from ..models.create_payment_connector_response import CreatePaymentConnectorResponse
from ..models.delete_payment_connector_response import DeletePaymentConnectorResponse
from ..models.get_payment_connector_response import GetPaymentConnectorResponse
from ..models.payments_managers_connectors_request import (
    PaymentsManagersConnectorsRequest,
    PaymentsManagersConnectorsRequestDict,
)
from ..models.payments_managers_connectors_request_update_payment_connector import (
    PaymentsManagersConnectorsRequestUpdatePaymentConnector,
    PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict,
)
from ..models.update_payment_connector_response import UpdatePaymentConnectorResponse
from ..server.server import Server


class Connectors:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectorsWithRawResponse(client, server, auth)

    def create_payment_connector(
        self,
        payment_manager_id: str,
        *,
        body: PaymentsManagersConnectorsRequest | PaymentsManagersConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePaymentConnectorResponse:
        """Creates a new payment connector for a payment manager. A payment connector integrates with a supported
        payment provider to enable payment processing capabilities.

        Args:
            payment_manager_id: The unique identifier of the payment manager to create the connector for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_payment_connector(
                payment_manager_id, body=body, request_options=request_options
            ),
        )

    def delete_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePaymentConnectorResponse:
        """Deletes a payment connector.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to delete.
            client_token: A unique, case-sensitive identifier to ensure that the API request completes no more than one
                time. If you don't specify this field, a value is randomly generated for you. If this token matches a
                previous request, the service ignores the request, but doesn't return an error. For more information,
                see Ensuring idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_payment_connector(
                payment_manager_id, payment_connector_id, client_token=client_token, request_options=request_options
            ),
        )

    def get_payment_connector(
        self, payment_manager_id: str, payment_connector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPaymentConnectorResponse:
        """Retrieves information about a specific payment connector.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_payment_connector(
                payment_manager_id, payment_connector_id, request_options=request_options
            ),
        )

    def update_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        body: (
            PaymentsManagersConnectorsRequestUpdatePaymentConnector
            | PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePaymentConnectorResponse:
        """Updates an existing payment connector. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_payment_connector(
                payment_manager_id, payment_connector_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ConnectorsWithRawResponse:
        return self._with_raw_response


class AsyncConnectors:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectorsWithRawResponse(client, server, auth)

    async def create_payment_connector(
        self,
        payment_manager_id: str,
        *,
        body: PaymentsManagersConnectorsRequest | PaymentsManagersConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePaymentConnectorResponse:
        """Creates a new payment connector for a payment manager. A payment connector integrates with a supported
        payment provider to enable payment processing capabilities.

        Args:
            payment_manager_id: The unique identifier of the payment manager to create the connector for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_payment_connector(
                payment_manager_id, body=body, request_options=request_options
            ),
        )

    async def delete_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePaymentConnectorResponse:
        """Deletes a payment connector.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to delete.
            client_token: A unique, case-sensitive identifier to ensure that the API request completes no more than one
                time. If you don't specify this field, a value is randomly generated for you. If this token matches a
                previous request, the service ignores the request, but doesn't return an error. For more information,
                see Ensuring idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_payment_connector(
                payment_manager_id, payment_connector_id, client_token=client_token, request_options=request_options
            ),
        )

    async def get_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPaymentConnectorResponse:
        """Retrieves information about a specific payment connector.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_payment_connector(
                payment_manager_id, payment_connector_id, request_options=request_options
            ),
        )

    async def update_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        body: (
            PaymentsManagersConnectorsRequestUpdatePaymentConnector
            | PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePaymentConnectorResponse:
        """Updates an existing payment connector. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_payment_connector(
                payment_manager_id, payment_connector_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConnectorsWithRawResponse:
        return self._with_raw_response


class ConnectorsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_payment_connector(
        self,
        payment_manager_id: str,
        *,
        body: PaymentsManagersConnectorsRequest | PaymentsManagersConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentConnectorResponse, CreatePaymentConnectorErrorBody]:
        """Creates a new payment connector for a payment manager. A payment connector integrates with a supported
        payment provider to enable payment processing capabilities.

        Args:
            payment_manager_id: The unique identifier of the payment manager to create the connector for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PaymentsManagersConnectorsRequest | PaymentsManagersConnectorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePaymentConnectorResponse],
            error_mapper=create_payment_connector_error_mapper,
            request_options=request_options,
        )

    def delete_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePaymentConnectorResponse, DeletePaymentConnectorErrorBody]:
        """Deletes a payment connector.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to delete.
            client_token: A unique, case-sensitive identifier to ensure that the API request completes no more than one
                time. If you don't specify this field, a value is randomly generated for you. If this token matches a
                previous request, the service ignores the request, but doesn't return an error. For more information,
                see Ensuring idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}"
            ),
            path_params=[
                param[str]("paymentManagerId", payment_manager_id),
                param[str]("paymentConnectorId", payment_connector_id),
            ],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePaymentConnectorResponse],
            error_mapper=delete_payment_connector_error_mapper,
            request_options=request_options,
        )

    def get_payment_connector(
        self, payment_manager_id: str, payment_connector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPaymentConnectorResponse, GetPaymentConnectorErrorBody]:
        """Retrieves information about a specific payment connector.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}"
            ),
            path_params=[
                param[str]("paymentManagerId", payment_manager_id),
                param[str]("paymentConnectorId", payment_connector_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPaymentConnectorResponse],
            error_mapper=get_payment_connector_error_mapper,
            request_options=request_options,
        )

    def update_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        body: (
            PaymentsManagersConnectorsRequestUpdatePaymentConnector
            | PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePaymentConnectorResponse, UpdatePaymentConnectorErrorBody]:
        """Updates an existing payment connector. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}"
            ),
            path_params=[
                param[str]("paymentManagerId", payment_manager_id),
                param[str]("paymentConnectorId", payment_connector_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    PaymentsManagersConnectorsRequestUpdatePaymentConnector
                    | PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePaymentConnectorResponse],
            error_mapper=update_payment_connector_error_mapper,
            request_options=request_options,
        )


class AsyncConnectorsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_payment_connector(
        self,
        payment_manager_id: str,
        *,
        body: PaymentsManagersConnectorsRequest | PaymentsManagersConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentConnectorResponse, CreatePaymentConnectorErrorBody]:
        """Creates a new payment connector for a payment manager. A payment connector integrates with a supported
        payment provider to enable payment processing capabilities.

        Args:
            payment_manager_id: The unique identifier of the payment manager to create the connector for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PaymentsManagersConnectorsRequest | PaymentsManagersConnectorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePaymentConnectorResponse],
            error_mapper=create_payment_connector_error_mapper,
            request_options=request_options,
        )

    async def delete_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePaymentConnectorResponse, DeletePaymentConnectorErrorBody]:
        """Deletes a payment connector.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to delete.
            client_token: A unique, case-sensitive identifier to ensure that the API request completes no more than one
                time. If you don't specify this field, a value is randomly generated for you. If this token matches a
                previous request, the service ignores the request, but doesn't return an error. For more information,
                see Ensuring idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}"
            ),
            path_params=[
                param[str]("paymentManagerId", payment_manager_id),
                param[str]("paymentConnectorId", payment_connector_id),
            ],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePaymentConnectorResponse],
            error_mapper=delete_payment_connector_error_mapper,
            request_options=request_options,
        )

    async def get_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentConnectorResponse, GetPaymentConnectorErrorBody]:
        """Retrieves information about a specific payment connector.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}"
            ),
            path_params=[
                param[str]("paymentManagerId", payment_manager_id),
                param[str]("paymentConnectorId", payment_connector_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPaymentConnectorResponse],
            error_mapper=get_payment_connector_error_mapper,
            request_options=request_options,
        )

    async def update_payment_connector(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        body: (
            PaymentsManagersConnectorsRequestUpdatePaymentConnector
            | PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePaymentConnectorResponse, UpdatePaymentConnectorErrorBody]:
        """Updates an existing payment connector. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}"
            ),
            path_params=[
                param[str]("paymentManagerId", payment_manager_id),
                param[str]("paymentConnectorId", payment_connector_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    PaymentsManagersConnectorsRequestUpdatePaymentConnector
                    | PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePaymentConnectorResponse],
            error_mapper=update_payment_connector_error_mapper,
            request_options=request_options,
        )
