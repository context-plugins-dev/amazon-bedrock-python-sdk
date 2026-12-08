<!-- Generated file — do not edit; regenerated with the SDK. -->

# Payments — operations

Accessor: `client.payments` · Source: `amazon_bedrock/apis/payments.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.payments.create_payment_instrument

- **Route**: `POST /payments/createPaymentInstrument`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_payment_instrument(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, x_amzn_bedrock_agent_core_payments_agent_name: str | None = None, body: PaymentsCreatePaymentInstrumentRequest | PaymentsCreatePaymentInstrumentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `x_amzn_bedrock_agent_core_payments_agent_name` — header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` · `body` — JSON body
- **Returns (parsed)**: `CreatePaymentInstrumentResponse`
- **Returns (raw)**: `ApiResult[CreatePaymentInstrumentResponse, CreatePaymentInstrumentErrorBody]`
- **Error**: `CreatePaymentInstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsCreatePaymentInstrumentRequest` | `amazon_bedrock/models/payments_create_payment_instrument_request.py` |
| `PaymentsCreatePaymentInstrumentRequestDict` | `amazon_bedrock/models/payments_create_payment_instrument_request.py` |
| `CreatePaymentInstrumentResponse` | `amazon_bedrock/models/create_payment_instrument_response.py` |
| `CreatePaymentInstrumentErrorBody` | `amazon_bedrock/errors/create_payment_instrument_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.create_payment_manager

- **Route**: `POST /payments/managers`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_payment_manager(*, body: PaymentsManagersRequest | PaymentsManagersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePaymentManagerResponse`
- **Returns (raw)**: `ApiResult[CreatePaymentManagerResponse, CreatePaymentManagerErrorBody]`
- **Error**: `CreatePaymentManagerErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsManagersRequest` | `amazon_bedrock/models/payments_managers_request.py` |
| `PaymentsManagersRequestDict` | `amazon_bedrock/models/payments_managers_request.py` |
| `CreatePaymentManagerResponse` | `amazon_bedrock/models/create_payment_manager_response.py` |
| `CreatePaymentManagerErrorBody` | `amazon_bedrock/errors/create_payment_manager_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.create_payment_session

- **Route**: `POST /payments/createPaymentSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_payment_session(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, x_amzn_bedrock_agent_core_payments_agent_name: str | None = None, body: PaymentsCreatePaymentSessionRequest | PaymentsCreatePaymentSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `x_amzn_bedrock_agent_core_payments_agent_name` — header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` · `body` — JSON body
- **Returns (parsed)**: `CreatePaymentSessionResponse`
- **Returns (raw)**: `ApiResult[CreatePaymentSessionResponse, CreatePaymentSessionErrorBody]`
- **Error**: `CreatePaymentSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsCreatePaymentSessionRequest` | `amazon_bedrock/models/payments_create_payment_session_request.py` |
| `PaymentsCreatePaymentSessionRequestDict` | `amazon_bedrock/models/payments_create_payment_session_request.py` |
| `CreatePaymentSessionResponse` | `amazon_bedrock/models/create_payment_session_response.py` |
| `CreatePaymentSessionErrorBody` | `amazon_bedrock/errors/create_payment_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.delete_payment_instrument

- **Route**: `POST /payments/deletePaymentInstrument`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_payment_instrument(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, body: PaymentsDeletePaymentInstrumentRequest | PaymentsDeletePaymentInstrumentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `body` — JSON body
- **Returns (parsed)**: `DeletePaymentInstrumentResponse`
- **Returns (raw)**: `ApiResult[DeletePaymentInstrumentResponse, DeletePaymentInstrumentErrorBody]`
- **Error**: `DeletePaymentInstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsDeletePaymentInstrumentRequest` | `amazon_bedrock/models/payments_delete_payment_instrument_request.py` |
| `PaymentsDeletePaymentInstrumentRequestDict` | `amazon_bedrock/models/payments_delete_payment_instrument_request.py` |
| `DeletePaymentInstrumentResponse` | `amazon_bedrock/models/delete_payment_instrument_response.py` |
| `DeletePaymentInstrumentErrorBody` | `amazon_bedrock/errors/delete_payment_instrument_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.delete_payment_manager

- **Route**: `DELETE /payments/managers/{paymentManagerId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_payment_manager(payment_manager_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`
- **Params**: `payment_manager_id` — path `paymentManagerId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeletePaymentManagerResponse`
- **Returns (raw)**: `ApiResult[DeletePaymentManagerResponse, DeletePaymentManagerErrorBody]`
- **Error**: `DeletePaymentManagerErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePaymentManagerResponse` | `amazon_bedrock/models/delete_payment_manager_response.py` |
| `DeletePaymentManagerErrorBody` | `amazon_bedrock/errors/delete_payment_manager_error.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.delete_payment_session

- **Route**: `POST /payments/deletePaymentSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_payment_session(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, body: PaymentsDeletePaymentSessionRequest | PaymentsDeletePaymentSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `body` — JSON body
- **Returns (parsed)**: `DeletePaymentSessionResponse`
- **Returns (raw)**: `ApiResult[DeletePaymentSessionResponse, DeletePaymentSessionErrorBody]`
- **Error**: `DeletePaymentSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsDeletePaymentSessionRequest` | `amazon_bedrock/models/payments_delete_payment_session_request.py` |
| `PaymentsDeletePaymentSessionRequestDict` | `amazon_bedrock/models/payments_delete_payment_session_request.py` |
| `DeletePaymentSessionResponse` | `amazon_bedrock/models/delete_payment_session_response.py` |
| `DeletePaymentSessionErrorBody` | `amazon_bedrock/errors/delete_payment_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.get_payment_instrument

- **Route**: `POST /payments/getPaymentInstrument`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_payment_instrument(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, x_amzn_bedrock_agent_core_payments_agent_name: str | None = None, body: PaymentsGetPaymentInstrumentRequest | PaymentsGetPaymentInstrumentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `x_amzn_bedrock_agent_core_payments_agent_name` — header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` · `body` — JSON body
- **Returns (parsed)**: `GetPaymentInstrumentResponse`
- **Returns (raw)**: `ApiResult[GetPaymentInstrumentResponse, GetPaymentInstrumentErrorBody]`
- **Error**: `GetPaymentInstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsGetPaymentInstrumentRequest` | `amazon_bedrock/models/payments_get_payment_instrument_request.py` |
| `PaymentsGetPaymentInstrumentRequestDict` | `amazon_bedrock/models/payments_get_payment_instrument_request.py` |
| `GetPaymentInstrumentResponse` | `amazon_bedrock/models/get_payment_instrument_response.py` |
| `GetPaymentInstrumentErrorBody` | `amazon_bedrock/errors/get_payment_instrument_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.get_payment_instrument_balance

- **Route**: `POST /payments/getPaymentInstrumentBalance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_payment_instrument_balance(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, x_amzn_bedrock_agent_core_payments_agent_name: str | None = None, body: PaymentsGetPaymentInstrumentBalanceRequest | PaymentsGetPaymentInstrumentBalanceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `x_amzn_bedrock_agent_core_payments_agent_name` — header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` · `body` — JSON body
- **Returns (parsed)**: `GetPaymentInstrumentBalanceResponse`
- **Returns (raw)**: `ApiResult[GetPaymentInstrumentBalanceResponse, GetPaymentInstrumentBalanceErrorBody]`
- **Error**: `GetPaymentInstrumentBalanceErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsGetPaymentInstrumentBalanceRequest` | `amazon_bedrock/models/payments_get_payment_instrument_balance_request.py` |
| `PaymentsGetPaymentInstrumentBalanceRequestDict` | `amazon_bedrock/models/payments_get_payment_instrument_balance_request.py` |
| `GetPaymentInstrumentBalanceResponse` | `amazon_bedrock/models/get_payment_instrument_balance_response.py` |
| `GetPaymentInstrumentBalanceErrorBody` | `amazon_bedrock/errors/get_payment_instrument_balance_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.get_payment_manager

- **Route**: `GET /payments/managers/{paymentManagerId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_payment_manager(payment_manager_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`
- **Params**: `payment_manager_id` — path `paymentManagerId`
- **Returns (parsed)**: `GetPaymentManagerResponse`
- **Returns (raw)**: `ApiResult[GetPaymentManagerResponse, GetPaymentManagerErrorBody]`
- **Error**: `GetPaymentManagerErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPaymentManagerResponse` | `amazon_bedrock/models/get_payment_manager_response.py` |
| `GetPaymentManagerErrorBody` | `amazon_bedrock/errors/get_payment_manager_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.get_payment_session

- **Route**: `POST /payments/getPaymentSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_payment_session(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, x_amzn_bedrock_agent_core_payments_agent_name: str | None = None, body: PaymentsGetPaymentSessionRequest | PaymentsGetPaymentSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `x_amzn_bedrock_agent_core_payments_agent_name` — header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` · `body` — JSON body
- **Returns (parsed)**: `GetPaymentSessionResponse`
- **Returns (raw)**: `ApiResult[GetPaymentSessionResponse, GetPaymentSessionErrorBody]`
- **Error**: `GetPaymentSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsGetPaymentSessionRequest` | `amazon_bedrock/models/payments_get_payment_session_request.py` |
| `PaymentsGetPaymentSessionRequestDict` | `amazon_bedrock/models/payments_get_payment_session_request.py` |
| `GetPaymentSessionResponse` | `amazon_bedrock/models/get_payment_session_response.py` |
| `GetPaymentSessionErrorBody` | `amazon_bedrock/errors/get_payment_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.list_payment_instruments

- **Route**: `POST /payments/listPaymentInstruments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_payment_instruments(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, x_amzn_bedrock_agent_core_payments_agent_name: str | None = None, body: PaymentsListPaymentInstrumentsRequest | PaymentsListPaymentInstrumentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `x_amzn_bedrock_agent_core_payments_agent_name` — header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` · `body` — JSON body
- **Returns (parsed)**: `ListPaymentInstrumentsResponse`
- **Returns (raw)**: `ApiResult[ListPaymentInstrumentsResponse, ListPaymentInstrumentsErrorBody]`
- **Error**: `ListPaymentInstrumentsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsListPaymentInstrumentsRequest` | `amazon_bedrock/models/payments_list_payment_instruments_request.py` |
| `PaymentsListPaymentInstrumentsRequestDict` | `amazon_bedrock/models/payments_list_payment_instruments_request.py` |
| `ListPaymentInstrumentsResponse` | `amazon_bedrock/models/list_payment_instruments_response.py` |
| `ListPaymentInstrumentsErrorBody` | `amazon_bedrock/errors/list_payment_instruments_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.list_payment_managers

- **Route**: `POST /payments/managers-list`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_payment_managers(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPaymentManagersResponse`
- **Returns (raw)**: `ApiResult[ListPaymentManagersResponse, ListPaymentManagersErrorBody]`
- **Error**: `ListPaymentManagersErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPaymentManagersResponse` | `amazon_bedrock/models/list_payment_managers_response.py` |
| `ListPaymentManagersErrorBody` | `amazon_bedrock/errors/list_payment_managers_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.list_payment_sessions

- **Route**: `POST /payments/listPaymentSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_payment_sessions(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, x_amzn_bedrock_agent_core_payments_agent_name: str | None = None, body: PaymentsListPaymentSessionsRequest | PaymentsListPaymentSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `x_amzn_bedrock_agent_core_payments_agent_name` — header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` · `body` — JSON body
- **Returns (parsed)**: `ListPaymentSessionsResponse`
- **Returns (raw)**: `ApiResult[ListPaymentSessionsResponse, ListPaymentSessionsErrorBody]`
- **Error**: `ListPaymentSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsListPaymentSessionsRequest` | `amazon_bedrock/models/payments_list_payment_sessions_request.py` |
| `PaymentsListPaymentSessionsRequestDict` | `amazon_bedrock/models/payments_list_payment_sessions_request.py` |
| `ListPaymentSessionsResponse` | `amazon_bedrock/models/list_payment_sessions_response.py` |
| `ListPaymentSessionsErrorBody` | `amazon_bedrock/errors/list_payment_sessions_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.process_payment

- **Route**: `POST /payments/processPayment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def process_payment(*, x_amzn_bedrock_agent_core_payments_user_id: str | None = None, x_amzn_bedrock_agent_core_payments_agent_name: str | None = None, body: PaymentsProcessPaymentRequest | PaymentsProcessPaymentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_bedrock_agent_core_payments_user_id` — header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` · `x_amzn_bedrock_agent_core_payments_agent_name` — header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` · `body` — JSON body
- **Returns (parsed)**: `ProcessPaymentResponse`
- **Returns (raw)**: `ApiResult[ProcessPaymentResponse, ProcessPaymentErrorBody]`
- **Error**: `ProcessPaymentErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsProcessPaymentRequest` | `amazon_bedrock/models/payments_process_payment_request.py` |
| `PaymentsProcessPaymentRequestDict` | `amazon_bedrock/models/payments_process_payment_request.py` |
| `ProcessPaymentResponse` | `amazon_bedrock/models/process_payment_response.py` |
| `ProcessPaymentErrorBody` | `amazon_bedrock/errors/process_payment_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.payments.update_payment_manager

- **Route**: `PATCH /payments/managers/{paymentManagerId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_payment_manager(payment_manager_id: str, *, body: PaymentsManagersRequestUpdatePaymentManager | PaymentsManagersRequestUpdatePaymentManagerDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`
- **Params**: `payment_manager_id` — path `paymentManagerId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePaymentManagerResponse`
- **Returns (raw)**: `ApiResult[UpdatePaymentManagerResponse, UpdatePaymentManagerErrorBody]`
- **Error**: `UpdatePaymentManagerErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsManagersRequestUpdatePaymentManager` | `amazon_bedrock/models/payments_managers_request_update_payment_manager.py` |
| `PaymentsManagersRequestUpdatePaymentManagerDict` | `amazon_bedrock/models/payments_managers_request_update_payment_manager.py` |
| `UpdatePaymentManagerResponse` | `amazon_bedrock/models/update_payment_manager_response.py` |
| `UpdatePaymentManagerErrorBody` | `amazon_bedrock/errors/update_payment_manager_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

