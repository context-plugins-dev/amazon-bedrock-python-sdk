<!-- Generated file — do not edit; regenerated with the SDK. -->

# Evaluators — operations

Accessor: `client.evaluators` · Source: `amazon_bedrock/apis/evaluators.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.evaluators.create_evaluator

- **Route**: `POST /evaluators/create`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_evaluator(*, body: EvaluatorsCreateRequest | EvaluatorsCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateEvaluatorResponse`
- **Returns (raw)**: `ApiResult[CreateEvaluatorResponse, CreateEvaluatorErrorBody]`
- **Error**: `CreateEvaluatorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluatorsCreateRequest` | `amazon_bedrock/models/evaluators_create_request.py` |
| `EvaluatorsCreateRequestDict` | `amazon_bedrock/models/evaluators_create_request.py` |
| `CreateEvaluatorResponse` | `amazon_bedrock/models/create_evaluator_response.py` |
| `CreateEvaluatorErrorBody` | `amazon_bedrock/errors/create_evaluator_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluators.delete_evaluator

- **Route**: `DELETE /evaluators/{evaluatorId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_evaluator(evaluator_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `evaluator_id`
- **Params**: `evaluator_id` — path `evaluatorId`
- **Returns (parsed)**: `DeleteEvaluatorResponse`
- **Returns (raw)**: `ApiResult[DeleteEvaluatorResponse, DeleteEvaluatorErrorBody]`
- **Error**: `DeleteEvaluatorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEvaluatorResponse` | `amazon_bedrock/models/delete_evaluator_response.py` |
| `DeleteEvaluatorErrorBody` | `amazon_bedrock/errors/delete_evaluator_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluators.get_evaluator

- **Route**: `GET /evaluators/{evaluatorId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_evaluator(evaluator_id: str, *, included_data: IncludedDataOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `evaluator_id`
- **Params**: `evaluator_id` — path `evaluatorId` · `included_data` — query `includedData`
- **Returns (parsed)**: `GetEvaluatorResponse`
- **Returns (raw)**: `ApiResult[GetEvaluatorResponse, GetEvaluatorErrorBody]`
- **Error**: `GetEvaluatorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IncludedDataOrStr` | `amazon_bedrock/models/enums/included_data.py` |
| `GetEvaluatorResponse` | `amazon_bedrock/models/get_evaluator_response.py` |
| `GetEvaluatorErrorBody` | `amazon_bedrock/errors/get_evaluator_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluators.list_evaluators

- **Route**: `POST /evaluators`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_evaluators(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListEvaluatorsResponse`
- **Returns (raw)**: `ApiResult[ListEvaluatorsResponse, ListEvaluatorsErrorBody]`
- **Error**: `ListEvaluatorsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEvaluatorsResponse` | `amazon_bedrock/models/list_evaluators_response.py` |
| `ListEvaluatorsErrorBody` | `amazon_bedrock/errors/list_evaluators_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluators.update_evaluator

- **Route**: `PUT /evaluators/{evaluatorId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_evaluator(evaluator_id: str, *, body: EvaluatorsRequest | EvaluatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `evaluator_id`
- **Params**: `evaluator_id` — path `evaluatorId` · `body` — JSON body
- **Returns (parsed)**: `UpdateEvaluatorResponse`
- **Returns (raw)**: `ApiResult[UpdateEvaluatorResponse, UpdateEvaluatorErrorBody]`
- **Error**: `UpdateEvaluatorErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluatorsRequest` | `amazon_bedrock/models/evaluators_request.py` |
| `EvaluatorsRequestDict` | `amazon_bedrock/models/evaluators_request.py` |
| `UpdateEvaluatorResponse` | `amazon_bedrock/models/update_evaluator_response.py` |
| `UpdateEvaluatorErrorBody` | `amazon_bedrock/errors/update_evaluator_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

