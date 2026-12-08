<!-- Generated file — do not edit; regenerated with the SDK. -->

# Connectors — operations

Accessor: `client.connectors` · Source: `amazon_bedrock/apis/connectors.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connectors.create_payment_connector

- **Route**: `POST /payments/managers/{paymentManagerId}/connectors`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_payment_connector(payment_manager_id: str, *, body: PaymentsManagersConnectorsRequest | PaymentsManagersConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`
- **Params**: `payment_manager_id` — path `paymentManagerId` · `body` — JSON body
- **Returns (parsed)**: `CreatePaymentConnectorResponse`
- **Returns (raw)**: `ApiResult[CreatePaymentConnectorResponse, CreatePaymentConnectorErrorBody]`
- **Error**: `CreatePaymentConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsManagersConnectorsRequest` | `amazon_bedrock/models/payments_managers_connectors_request.py` |
| `PaymentsManagersConnectorsRequestDict` | `amazon_bedrock/models/payments_managers_connectors_request.py` |
| `CreatePaymentConnectorResponse` | `amazon_bedrock/models/create_payment_connector_response.py` |
| `CreatePaymentConnectorErrorBody` | `amazon_bedrock/errors/create_payment_connector_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.connectors.delete_payment_connector

- **Route**: `DELETE /payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_payment_connector(payment_manager_id: str, payment_connector_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`, `payment_connector_id`
- **Params**: `payment_manager_id` — path `paymentManagerId` · `payment_connector_id` — path `paymentConnectorId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeletePaymentConnectorResponse`
- **Returns (raw)**: `ApiResult[DeletePaymentConnectorResponse, DeletePaymentConnectorErrorBody]`
- **Error**: `DeletePaymentConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePaymentConnectorResponse` | `amazon_bedrock/models/delete_payment_connector_response.py` |
| `DeletePaymentConnectorErrorBody` | `amazon_bedrock/errors/delete_payment_connector_error.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.connectors.get_payment_connector

- **Route**: `GET /payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_payment_connector(payment_manager_id: str, payment_connector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`, `payment_connector_id`
- **Params**: `payment_manager_id` — path `paymentManagerId` · `payment_connector_id` — path `paymentConnectorId`
- **Returns (parsed)**: `GetPaymentConnectorResponse`
- **Returns (raw)**: `ApiResult[GetPaymentConnectorResponse, GetPaymentConnectorErrorBody]`
- **Error**: `GetPaymentConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPaymentConnectorResponse` | `amazon_bedrock/models/get_payment_connector_response.py` |
| `GetPaymentConnectorErrorBody` | `amazon_bedrock/errors/get_payment_connector_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.connectors.update_payment_connector

- **Route**: `PATCH /payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_payment_connector(payment_manager_id: str, payment_connector_id: str, *, body: PaymentsManagersConnectorsRequestUpdatePaymentConnector | PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`, `payment_connector_id`
- **Params**: `payment_manager_id` — path `paymentManagerId` · `payment_connector_id` — path `paymentConnectorId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePaymentConnectorResponse`
- **Returns (raw)**: `ApiResult[UpdatePaymentConnectorResponse, UpdatePaymentConnectorErrorBody]`
- **Error**: `UpdatePaymentConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsManagersConnectorsRequestUpdatePaymentConnector` | `amazon_bedrock/models/payments_managers_connectors_request_update_payment_connector.py` |
| `PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict` | `amazon_bedrock/models/payments_managers_connectors_request_update_payment_connector.py` |
| `UpdatePaymentConnectorResponse` | `amazon_bedrock/models/update_payment_connector_response.py` |
| `UpdatePaymentConnectorErrorBody` | `amazon_bedrock/errors/update_payment_connector_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

