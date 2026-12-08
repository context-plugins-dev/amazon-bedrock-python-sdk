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
from ..errors.create_payment_instrument_error import (
    CreatePaymentInstrumentErrorBody,
    create_payment_instrument_error_mapper,
)
from ..errors.create_payment_manager_error import CreatePaymentManagerErrorBody, create_payment_manager_error_mapper
from ..errors.create_payment_session_error import CreatePaymentSessionErrorBody, create_payment_session_error_mapper
from ..errors.delete_payment_instrument_error import (
    DeletePaymentInstrumentErrorBody,
    delete_payment_instrument_error_mapper,
)
from ..errors.delete_payment_manager_error import DeletePaymentManagerErrorBody, delete_payment_manager_error_mapper
from ..errors.delete_payment_session_error import DeletePaymentSessionErrorBody, delete_payment_session_error_mapper
from ..errors.get_payment_instrument_balance_error import (
    GetPaymentInstrumentBalanceErrorBody,
    get_payment_instrument_balance_error_mapper,
)
from ..errors.get_payment_instrument_error import GetPaymentInstrumentErrorBody, get_payment_instrument_error_mapper
from ..errors.get_payment_manager_error import GetPaymentManagerErrorBody, get_payment_manager_error_mapper
from ..errors.get_payment_session_error import GetPaymentSessionErrorBody, get_payment_session_error_mapper
from ..errors.list_payment_instruments_error import (
    ListPaymentInstrumentsErrorBody,
    list_payment_instruments_error_mapper,
)
from ..errors.list_payment_managers_error import ListPaymentManagersErrorBody, list_payment_managers_error_mapper
from ..errors.list_payment_sessions_error import ListPaymentSessionsErrorBody, list_payment_sessions_error_mapper
from ..errors.process_payment_error import ProcessPaymentErrorBody, process_payment_error_mapper
from ..errors.update_payment_manager_error import UpdatePaymentManagerErrorBody, update_payment_manager_error_mapper
from ..models.create_payment_instrument_response import CreatePaymentInstrumentResponse
from ..models.create_payment_manager_response import CreatePaymentManagerResponse
from ..models.create_payment_session_response import CreatePaymentSessionResponse
from ..models.delete_payment_instrument_response import DeletePaymentInstrumentResponse
from ..models.delete_payment_manager_response import DeletePaymentManagerResponse
from ..models.delete_payment_session_response import DeletePaymentSessionResponse
from ..models.get_payment_instrument_balance_response import GetPaymentInstrumentBalanceResponse
from ..models.get_payment_instrument_response import GetPaymentInstrumentResponse
from ..models.get_payment_manager_response import GetPaymentManagerResponse
from ..models.get_payment_session_response import GetPaymentSessionResponse
from ..models.list_payment_instruments_response import ListPaymentInstrumentsResponse
from ..models.list_payment_managers_response import ListPaymentManagersResponse
from ..models.list_payment_sessions_response import ListPaymentSessionsResponse
from ..models.payments_create_payment_instrument_request import (
    PaymentsCreatePaymentInstrumentRequest,
    PaymentsCreatePaymentInstrumentRequestDict,
)
from ..models.payments_create_payment_session_request import (
    PaymentsCreatePaymentSessionRequest,
    PaymentsCreatePaymentSessionRequestDict,
)
from ..models.payments_delete_payment_instrument_request import (
    PaymentsDeletePaymentInstrumentRequest,
    PaymentsDeletePaymentInstrumentRequestDict,
)
from ..models.payments_delete_payment_session_request import (
    PaymentsDeletePaymentSessionRequest,
    PaymentsDeletePaymentSessionRequestDict,
)
from ..models.payments_get_payment_instrument_balance_request import (
    PaymentsGetPaymentInstrumentBalanceRequest,
    PaymentsGetPaymentInstrumentBalanceRequestDict,
)
from ..models.payments_get_payment_instrument_request import (
    PaymentsGetPaymentInstrumentRequest,
    PaymentsGetPaymentInstrumentRequestDict,
)
from ..models.payments_get_payment_session_request import (
    PaymentsGetPaymentSessionRequest,
    PaymentsGetPaymentSessionRequestDict,
)
from ..models.payments_list_payment_instruments_request import (
    PaymentsListPaymentInstrumentsRequest,
    PaymentsListPaymentInstrumentsRequestDict,
)
from ..models.payments_list_payment_sessions_request import (
    PaymentsListPaymentSessionsRequest,
    PaymentsListPaymentSessionsRequestDict,
)
from ..models.payments_managers_request import PaymentsManagersRequest, PaymentsManagersRequestDict
from ..models.payments_managers_request_update_payment_manager import (
    PaymentsManagersRequestUpdatePaymentManager,
    PaymentsManagersRequestUpdatePaymentManagerDict,
)
from ..models.payments_process_payment_request import PaymentsProcessPaymentRequest, PaymentsProcessPaymentRequestDict
from ..models.process_payment_response import ProcessPaymentResponse
from ..models.update_payment_manager_response import UpdatePaymentManagerResponse
from ..server.server import Server


class Payments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PaymentsWithRawResponse(client, server, auth)

    def create_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsCreatePaymentInstrumentRequest | PaymentsCreatePaymentInstrumentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePaymentInstrumentResponse:
        """Create a new payment instrument for a connector.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_payment_instrument(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    def create_payment_manager(
        self,
        *,
        body: PaymentsManagersRequest | PaymentsManagersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePaymentManagerResponse:
        """Creates a new payment manager in your Amazon Web Services account. A payment manager serves as the top-level
        resource for managing payment processing capabilities, including payment connectors that integrate with
        supported payment providers. If you specify CUSTOM_JWT as the authorizerType, you must provide an
        authorizerConfiguration.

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
        return unwrap(self._with_raw_response.create_payment_manager(body=body, request_options=request_options))

    def create_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsCreatePaymentSessionRequest | PaymentsCreatePaymentSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePaymentSessionResponse:
        """Create a new payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment session.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_payment_session(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    def delete_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        body: PaymentsDeletePaymentInstrumentRequest | PaymentsDeletePaymentInstrumentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePaymentInstrumentResponse:
        """Deletes a payment instrument. This is a soft delete operation that preserves the record for audit and
        compliance purposes.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID making the delete request. Must match the
                instrument's userId.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_payment_instrument(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                body=body,
                request_options=request_options,
            ),
        )

    def delete_payment_manager(
        self,
        payment_manager_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePaymentManagerResponse:
        """Deletes a payment manager. All payment connectors associated with the payment manager must be deleted before
        the payment manager can be deleted. This operation initiates the deletion process asynchronously.

        Args:
            payment_manager_id: The unique identifier of the payment manager to delete.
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
            self._with_raw_response.delete_payment_manager(
                payment_manager_id, client_token=client_token, request_options=request_options
            ),
        )

    def delete_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        body: PaymentsDeletePaymentSessionRequest | PaymentsDeletePaymentSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePaymentSessionResponse:
        """Deletes a payment session. This permanently removes the payment session record.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID making the delete request. Must match the session's
                userId.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_payment_session(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                body=body,
                request_options=request_options,
            ),
        )

    def get_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentInstrumentRequest | PaymentsGetPaymentInstrumentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPaymentInstrumentResponse:
        """Get a payment instrument by ID.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_payment_instrument(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    def get_payment_instrument_balance(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentInstrumentBalanceRequest | PaymentsGetPaymentInstrumentBalanceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPaymentInstrumentBalanceResponse:
        """Get the balance of a payment instrument.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_payment_instrument_balance(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    def get_payment_manager(
        self, payment_manager_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPaymentManagerResponse:
        """Retrieves information about a specific payment manager.

        Args:
            payment_manager_id: The unique identifier of the payment manager to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_payment_manager(payment_manager_id, request_options=request_options))

    def get_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentSessionRequest | PaymentsGetPaymentSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPaymentSessionResponse:
        """Get a payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment session.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_payment_session(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    def list_payment_instruments(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsListPaymentInstrumentsRequest | PaymentsListPaymentInstrumentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPaymentInstrumentsResponse:
        """List payment instruments for a manager.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with the payment instruments.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_payment_instruments(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    def list_payment_managers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPaymentManagersResponse:
        """Lists all payment managers in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_payment_managers(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_payment_sessions(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsListPaymentSessionsRequest | PaymentsListPaymentSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPaymentSessionsResponse:
        """List payment sessions.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with the payment sessions.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_payment_sessions(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    def process_payment(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsProcessPaymentRequest | PaymentsProcessPaymentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProcessPaymentResponse:
        """Processes a payment using a payment instrument within a payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.process_payment(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    def update_payment_manager(
        self,
        payment_manager_id: str,
        *,
        body: (
            PaymentsManagersRequestUpdatePaymentManager | PaymentsManagersRequestUpdatePaymentManagerDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePaymentManagerResponse:
        """Updates an existing payment manager. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change.

        Args:
            payment_manager_id: The unique identifier of the payment manager to update.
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
            self._with_raw_response.update_payment_manager(
                payment_manager_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PaymentsWithRawResponse:
        return self._with_raw_response


class AsyncPayments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPaymentsWithRawResponse(client, server, auth)

    async def create_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsCreatePaymentInstrumentRequest | PaymentsCreatePaymentInstrumentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePaymentInstrumentResponse:
        """Create a new payment instrument for a connector.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_payment_instrument(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_payment_manager(
        self,
        *,
        body: PaymentsManagersRequest | PaymentsManagersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePaymentManagerResponse:
        """Creates a new payment manager in your Amazon Web Services account. A payment manager serves as the top-level
        resource for managing payment processing capabilities, including payment connectors that integrate with
        supported payment providers. If you specify CUSTOM_JWT as the authorizerType, you must provide an
        authorizerConfiguration.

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
        return unwrap(await self._with_raw_response.create_payment_manager(body=body, request_options=request_options))

    async def create_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsCreatePaymentSessionRequest | PaymentsCreatePaymentSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePaymentSessionResponse:
        """Create a new payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment session.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_payment_session(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    async def delete_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        body: PaymentsDeletePaymentInstrumentRequest | PaymentsDeletePaymentInstrumentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePaymentInstrumentResponse:
        """Deletes a payment instrument. This is a soft delete operation that preserves the record for audit and
        compliance purposes.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID making the delete request. Must match the
                instrument's userId.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_payment_instrument(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                body=body,
                request_options=request_options,
            ),
        )

    async def delete_payment_manager(
        self,
        payment_manager_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePaymentManagerResponse:
        """Deletes a payment manager. All payment connectors associated with the payment manager must be deleted before
        the payment manager can be deleted. This operation initiates the deletion process asynchronously.

        Args:
            payment_manager_id: The unique identifier of the payment manager to delete.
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
            await self._with_raw_response.delete_payment_manager(
                payment_manager_id, client_token=client_token, request_options=request_options
            ),
        )

    async def delete_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        body: PaymentsDeletePaymentSessionRequest | PaymentsDeletePaymentSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePaymentSessionResponse:
        """Deletes a payment session. This permanently removes the payment session record.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID making the delete request. Must match the session's
                userId.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_payment_session(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                body=body,
                request_options=request_options,
            ),
        )

    async def get_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentInstrumentRequest | PaymentsGetPaymentInstrumentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPaymentInstrumentResponse:
        """Get a payment instrument by ID.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_payment_instrument(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    async def get_payment_instrument_balance(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentInstrumentBalanceRequest | PaymentsGetPaymentInstrumentBalanceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPaymentInstrumentBalanceResponse:
        """Get the balance of a payment instrument.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_payment_instrument_balance(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    async def get_payment_manager(
        self, payment_manager_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPaymentManagerResponse:
        """Retrieves information about a specific payment manager.

        Args:
            payment_manager_id: The unique identifier of the payment manager to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_payment_manager(payment_manager_id, request_options=request_options)
        )

    async def get_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentSessionRequest | PaymentsGetPaymentSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPaymentSessionResponse:
        """Get a payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment session.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_payment_session(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_payment_instruments(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsListPaymentInstrumentsRequest | PaymentsListPaymentInstrumentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPaymentInstrumentsResponse:
        """List payment instruments for a manager.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with the payment instruments.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_payment_instruments(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_payment_managers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPaymentManagersResponse:
        """Lists all payment managers in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_payment_managers(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_payment_sessions(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsListPaymentSessionsRequest | PaymentsListPaymentSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPaymentSessionsResponse:
        """List payment sessions.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with the payment sessions.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_payment_sessions(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    async def process_payment(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsProcessPaymentRequest | PaymentsProcessPaymentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProcessPaymentResponse:
        """Processes a payment using a payment instrument within a payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; SubscriptionRequiredException ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``BedrockAgentcoreValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.process_payment(
                x_amzn_bedrock_agent_core_payments_user_id=x_amzn_bedrock_agent_core_payments_user_id,
                x_amzn_bedrock_agent_core_payments_agent_name=x_amzn_bedrock_agent_core_payments_agent_name,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_payment_manager(
        self,
        payment_manager_id: str,
        *,
        body: (
            PaymentsManagersRequestUpdatePaymentManager | PaymentsManagersRequestUpdatePaymentManagerDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePaymentManagerResponse:
        """Updates an existing payment manager. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change.

        Args:
            payment_manager_id: The unique identifier of the payment manager to update.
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
            await self._with_raw_response.update_payment_manager(
                payment_manager_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPaymentsWithRawResponse:
        return self._with_raw_response


class PaymentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsCreatePaymentInstrumentRequest | PaymentsCreatePaymentInstrumentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentInstrumentResponse, CreatePaymentInstrumentErrorBody]:
        """Create a new payment instrument for a connector.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/createPaymentInstrument"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsCreatePaymentInstrumentRequest | PaymentsCreatePaymentInstrumentRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePaymentInstrumentResponse],
            error_mapper=create_payment_instrument_error_mapper,
            request_options=request_options,
        )

    def create_payment_manager(
        self,
        *,
        body: PaymentsManagersRequest | PaymentsManagersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentManagerResponse, CreatePaymentManagerErrorBody]:
        """Creates a new payment manager in your Amazon Web Services account. A payment manager serves as the top-level
        resource for managing payment processing capabilities, including payment connectors that integrate with
        supported payment providers. If you specify CUSTOM_JWT as the authorizerType, you must provide an
        authorizerConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/payments/managers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PaymentsManagersRequest | PaymentsManagersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePaymentManagerResponse],
            error_mapper=create_payment_manager_error_mapper,
            request_options=request_options,
        )

    def create_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsCreatePaymentSessionRequest | PaymentsCreatePaymentSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentSessionResponse, CreatePaymentSessionErrorBody]:
        """Create a new payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment session.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/createPaymentSession"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsCreatePaymentSessionRequest | PaymentsCreatePaymentSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePaymentSessionResponse],
            error_mapper=create_payment_session_error_mapper,
            request_options=request_options,
        )

    def delete_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        body: PaymentsDeletePaymentInstrumentRequest | PaymentsDeletePaymentInstrumentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePaymentInstrumentResponse, DeletePaymentInstrumentErrorBody]:
        """Deletes a payment instrument. This is a soft delete operation that preserves the record for audit and
        compliance purposes.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID making the delete request. Must match the
                instrument's userId.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/deletePaymentInstrument"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsDeletePaymentInstrumentRequest | PaymentsDeletePaymentInstrumentRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePaymentInstrumentResponse],
            error_mapper=delete_payment_instrument_error_mapper,
            request_options=request_options,
        )

    def delete_payment_manager(
        self,
        payment_manager_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePaymentManagerResponse, DeletePaymentManagerErrorBody]:
        """Deletes a payment manager. All payment connectors associated with the payment manager must be deleted before
        the payment manager can be deleted. This operation initiates the deletion process asynchronously.

        Args:
            payment_manager_id: The unique identifier of the payment manager to delete.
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
                "/payments/managers/{paymentManagerId}"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePaymentManagerResponse],
            error_mapper=delete_payment_manager_error_mapper,
            request_options=request_options,
        )

    def delete_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        body: PaymentsDeletePaymentSessionRequest | PaymentsDeletePaymentSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePaymentSessionResponse, DeletePaymentSessionErrorBody]:
        """Deletes a payment session. This permanently removes the payment session record.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID making the delete request. Must match the session's
                userId.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/deletePaymentSession"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsDeletePaymentSessionRequest | PaymentsDeletePaymentSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePaymentSessionResponse],
            error_mapper=delete_payment_session_error_mapper,
            request_options=request_options,
        )

    def get_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentInstrumentRequest | PaymentsGetPaymentInstrumentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentInstrumentResponse, GetPaymentInstrumentErrorBody]:
        """Get a payment instrument by ID.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/getPaymentInstrument"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsGetPaymentInstrumentRequest | PaymentsGetPaymentInstrumentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPaymentInstrumentResponse],
            error_mapper=get_payment_instrument_error_mapper,
            request_options=request_options,
        )

    def get_payment_instrument_balance(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentInstrumentBalanceRequest | PaymentsGetPaymentInstrumentBalanceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentInstrumentBalanceResponse, GetPaymentInstrumentBalanceErrorBody]:
        """Get the balance of a payment instrument.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/getPaymentInstrumentBalance"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                PaymentsGetPaymentInstrumentBalanceRequest | PaymentsGetPaymentInstrumentBalanceRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPaymentInstrumentBalanceResponse],
            error_mapper=get_payment_instrument_balance_error_mapper,
            request_options=request_options,
        )

    def get_payment_manager(
        self, payment_manager_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPaymentManagerResponse, GetPaymentManagerErrorBody]:
        """Retrieves information about a specific payment manager.

        Args:
            payment_manager_id: The unique identifier of the payment manager to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPaymentManagerResponse],
            error_mapper=get_payment_manager_error_mapper,
            request_options=request_options,
        )

    def get_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentSessionRequest | PaymentsGetPaymentSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentSessionResponse, GetPaymentSessionErrorBody]:
        """Get a payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment session.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/getPaymentSession"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsGetPaymentSessionRequest | PaymentsGetPaymentSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPaymentSessionResponse],
            error_mapper=get_payment_session_error_mapper,
            request_options=request_options,
        )

    def list_payment_instruments(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsListPaymentInstrumentsRequest | PaymentsListPaymentInstrumentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentInstrumentsResponse, ListPaymentInstrumentsErrorBody]:
        """List payment instruments for a manager.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with the payment instruments.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/listPaymentInstruments"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsListPaymentInstrumentsRequest | PaymentsListPaymentInstrumentsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPaymentInstrumentsResponse],
            error_mapper=list_payment_instruments_error_mapper,
            request_options=request_options,
        )

    def list_payment_managers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentManagersResponse, ListPaymentManagersErrorBody]:
        """Lists all payment managers in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/payments/managers-list"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPaymentManagersResponse],
            error_mapper=list_payment_managers_error_mapper,
            request_options=request_options,
        )

    def list_payment_sessions(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsListPaymentSessionsRequest | PaymentsListPaymentSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentSessionsResponse, ListPaymentSessionsErrorBody]:
        """List payment sessions.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with the payment sessions.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/listPaymentSessions"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsListPaymentSessionsRequest | PaymentsListPaymentSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPaymentSessionsResponse],
            error_mapper=list_payment_sessions_error_mapper,
            request_options=request_options,
        )

    def process_payment(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsProcessPaymentRequest | PaymentsProcessPaymentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProcessPaymentResponse, ProcessPaymentErrorBody]:
        """Processes a payment using a payment instrument within a payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/processPayment"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsProcessPaymentRequest | PaymentsProcessPaymentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProcessPaymentResponse],
            error_mapper=process_payment_error_mapper,
            request_options=request_options,
        )

    def update_payment_manager(
        self,
        payment_manager_id: str,
        *,
        body: (
            PaymentsManagersRequestUpdatePaymentManager | PaymentsManagersRequestUpdatePaymentManagerDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePaymentManagerResponse, UpdatePaymentManagerErrorBody]:
        """Updates an existing payment manager. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change.

        Args:
            payment_manager_id: The unique identifier of the payment manager to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PaymentsManagersRequestUpdatePaymentManager | PaymentsManagersRequestUpdatePaymentManagerDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePaymentManagerResponse],
            error_mapper=update_payment_manager_error_mapper,
            request_options=request_options,
        )


class AsyncPaymentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsCreatePaymentInstrumentRequest | PaymentsCreatePaymentInstrumentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentInstrumentResponse, CreatePaymentInstrumentErrorBody]:
        """Create a new payment instrument for a connector.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/createPaymentInstrument"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsCreatePaymentInstrumentRequest | PaymentsCreatePaymentInstrumentRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePaymentInstrumentResponse],
            error_mapper=create_payment_instrument_error_mapper,
            request_options=request_options,
        )

    async def create_payment_manager(
        self,
        *,
        body: PaymentsManagersRequest | PaymentsManagersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentManagerResponse, CreatePaymentManagerErrorBody]:
        """Creates a new payment manager in your Amazon Web Services account. A payment manager serves as the top-level
        resource for managing payment processing capabilities, including payment connectors that integrate with
        supported payment providers. If you specify CUSTOM_JWT as the authorizerType, you must provide an
        authorizerConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/payments/managers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PaymentsManagersRequest | PaymentsManagersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePaymentManagerResponse],
            error_mapper=create_payment_manager_error_mapper,
            request_options=request_options,
        )

    async def create_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsCreatePaymentSessionRequest | PaymentsCreatePaymentSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePaymentSessionResponse, CreatePaymentSessionErrorBody]:
        """Create a new payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment session.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/createPaymentSession"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsCreatePaymentSessionRequest | PaymentsCreatePaymentSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePaymentSessionResponse],
            error_mapper=create_payment_session_error_mapper,
            request_options=request_options,
        )

    async def delete_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        body: PaymentsDeletePaymentInstrumentRequest | PaymentsDeletePaymentInstrumentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePaymentInstrumentResponse, DeletePaymentInstrumentErrorBody]:
        """Deletes a payment instrument. This is a soft delete operation that preserves the record for audit and
        compliance purposes.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID making the delete request. Must match the
                instrument's userId.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/deletePaymentInstrument"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsDeletePaymentInstrumentRequest | PaymentsDeletePaymentInstrumentRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePaymentInstrumentResponse],
            error_mapper=delete_payment_instrument_error_mapper,
            request_options=request_options,
        )

    async def delete_payment_manager(
        self,
        payment_manager_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePaymentManagerResponse, DeletePaymentManagerErrorBody]:
        """Deletes a payment manager. All payment connectors associated with the payment manager must be deleted before
        the payment manager can be deleted. This operation initiates the deletion process asynchronously.

        Args:
            payment_manager_id: The unique identifier of the payment manager to delete.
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
                "/payments/managers/{paymentManagerId}"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePaymentManagerResponse],
            error_mapper=delete_payment_manager_error_mapper,
            request_options=request_options,
        )

    async def delete_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        body: PaymentsDeletePaymentSessionRequest | PaymentsDeletePaymentSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePaymentSessionResponse, DeletePaymentSessionErrorBody]:
        """Deletes a payment session. This permanently removes the payment session record.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID making the delete request. Must match the session's
                userId.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/deletePaymentSession"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsDeletePaymentSessionRequest | PaymentsDeletePaymentSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePaymentSessionResponse],
            error_mapper=delete_payment_session_error_mapper,
            request_options=request_options,
        )

    async def get_payment_instrument(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentInstrumentRequest | PaymentsGetPaymentInstrumentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentInstrumentResponse, GetPaymentInstrumentErrorBody]:
        """Get a payment instrument by ID.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/getPaymentInstrument"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsGetPaymentInstrumentRequest | PaymentsGetPaymentInstrumentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPaymentInstrumentResponse],
            error_mapper=get_payment_instrument_error_mapper,
            request_options=request_options,
        )

    async def get_payment_instrument_balance(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentInstrumentBalanceRequest | PaymentsGetPaymentInstrumentBalanceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentInstrumentBalanceResponse, GetPaymentInstrumentBalanceErrorBody]:
        """Get the balance of a payment instrument.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment instrument.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/getPaymentInstrumentBalance"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                PaymentsGetPaymentInstrumentBalanceRequest | PaymentsGetPaymentInstrumentBalanceRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPaymentInstrumentBalanceResponse],
            error_mapper=get_payment_instrument_balance_error_mapper,
            request_options=request_options,
        )

    async def get_payment_manager(
        self, payment_manager_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPaymentManagerResponse, GetPaymentManagerErrorBody]:
        """Retrieves information about a specific payment manager.

        Args:
            payment_manager_id: The unique identifier of the payment manager to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPaymentManagerResponse],
            error_mapper=get_payment_manager_error_mapper,
            request_options=request_options,
        )

    async def get_payment_session(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsGetPaymentSessionRequest | PaymentsGetPaymentSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPaymentSessionResponse, GetPaymentSessionErrorBody]:
        """Get a payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment session.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/getPaymentSession"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsGetPaymentSessionRequest | PaymentsGetPaymentSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPaymentSessionResponse],
            error_mapper=get_payment_session_error_mapper,
            request_options=request_options,
        )

    async def list_payment_instruments(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsListPaymentInstrumentsRequest | PaymentsListPaymentInstrumentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentInstrumentsResponse, ListPaymentInstrumentsErrorBody]:
        """List payment instruments for a manager.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with the payment instruments.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/listPaymentInstruments"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsListPaymentInstrumentsRequest | PaymentsListPaymentInstrumentsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPaymentInstrumentsResponse],
            error_mapper=list_payment_instruments_error_mapper,
            request_options=request_options,
        )

    async def list_payment_managers(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentManagersResponse, ListPaymentManagersErrorBody]:
        """Lists all payment managers in the account.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/payments/managers-list"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPaymentManagersResponse],
            error_mapper=list_payment_managers_error_mapper,
            request_options=request_options,
        )

    async def list_payment_sessions(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsListPaymentSessionsRequest | PaymentsListPaymentSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentSessionsResponse, ListPaymentSessionsErrorBody]:
        """List payment sessions.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with the payment sessions.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/listPaymentSessions"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsListPaymentSessionsRequest | PaymentsListPaymentSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPaymentSessionsResponse],
            error_mapper=list_payment_sessions_error_mapper,
            request_options=request_options,
        )

    async def process_payment(
        self,
        *,
        x_amzn_bedrock_agent_core_payments_user_id: str | None = None,
        x_amzn_bedrock_agent_core_payments_agent_name: str | None = None,
        body: PaymentsProcessPaymentRequest | PaymentsProcessPaymentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProcessPaymentResponse, ProcessPaymentErrorBody]:
        """Processes a payment using a payment instrument within a payment session.

        Args:
            x_amzn_bedrock_agent_core_payments_user_id: The user ID associated with this payment.
            x_amzn_bedrock_agent_core_payments_agent_name: The agent name associated with this request, used for
                observability.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/payments/processPayment"),
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-User-Id", x_amzn_bedrock_agent_core_payments_user_id
                ),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Payments-Agent-Name", x_amzn_bedrock_agent_core_payments_agent_name
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[PaymentsProcessPaymentRequest | PaymentsProcessPaymentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProcessPaymentResponse],
            error_mapper=process_payment_error_mapper,
            request_options=request_options,
        )

    async def update_payment_manager(
        self,
        payment_manager_id: str,
        *,
        body: (
            PaymentsManagersRequestUpdatePaymentManager | PaymentsManagersRequestUpdatePaymentManagerDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePaymentManagerResponse, UpdatePaymentManagerErrorBody]:
        """Updates an existing payment manager. This operation uses PATCH semantics, so you only need to specify the
        fields you want to change.

        Args:
            payment_manager_id: The unique identifier of the payment manager to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PaymentsManagersRequestUpdatePaymentManager | PaymentsManagersRequestUpdatePaymentManagerDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePaymentManagerResponse],
            error_mapper=update_payment_manager_error_mapper,
            request_options=request_options,
        )
