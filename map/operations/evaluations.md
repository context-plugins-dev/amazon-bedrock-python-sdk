<!-- Generated file — do not edit; regenerated with the SDK. -->

# Evaluations — operations

Accessor: `client.evaluations` · Source: `amazon_bedrock/apis/evaluations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.evaluations.delete_batch_evaluation

- **Route**: `DELETE /evaluations/batch-evaluate/{batchEvaluationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_batch_evaluation(batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `batch_evaluation_id`
- **Params**: `batch_evaluation_id` — path `batchEvaluationId`
- **Returns (parsed)**: `DeleteBatchEvaluationResponse`
- **Returns (raw)**: `ApiResult[DeleteBatchEvaluationResponse, DeleteBatchEvaluationErrorBody]`
- **Error**: `DeleteBatchEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBatchEvaluationResponse` | `amazon_bedrock/models/delete_batch_evaluation_response.py` |
| `DeleteBatchEvaluationErrorBody` | `amazon_bedrock/errors/delete_batch_evaluation_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluations.evaluate

- **Route**: `POST /evaluations/evaluate/{evaluatorId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def evaluate(evaluator_id: str, *, body: EvaluationsEvaluateRequest | EvaluationsEvaluateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `evaluator_id`
- **Params**: `evaluator_id` — path `evaluatorId` · `body` — JSON body
- **Returns (parsed)**: `EvaluateResponse`
- **Returns (raw)**: `ApiResult[EvaluateResponse, EvaluateErrorBody]`
- **Error**: `EvaluateErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationsEvaluateRequest` | `amazon_bedrock/models/evaluations_evaluate_request.py` |
| `EvaluationsEvaluateRequestDict` | `amazon_bedrock/models/evaluations_evaluate_request.py` |
| `EvaluateResponse` | `amazon_bedrock/models/evaluate_response.py` |
| `EvaluateErrorBody` | `amazon_bedrock/errors/evaluate_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluations.get_batch_evaluation

- **Route**: `GET /evaluations/batch-evaluate/{batchEvaluationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_batch_evaluation(batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `batch_evaluation_id`
- **Params**: `batch_evaluation_id` — path `batchEvaluationId`
- **Returns (parsed)**: `GetBatchEvaluationResponse`
- **Returns (raw)**: `ApiResult[GetBatchEvaluationResponse, GetBatchEvaluationErrorBody]`
- **Error**: `GetBatchEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBatchEvaluationResponse` | `amazon_bedrock/models/get_batch_evaluation_response.py` |
| `GetBatchEvaluationErrorBody` | `amazon_bedrock/errors/get_batch_evaluation_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluations.list_batch_evaluations

- **Route**: `GET /evaluations/batch-evaluate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_batch_evaluations(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListBatchEvaluationsResponse`
- **Returns (raw)**: `ApiResult[ListBatchEvaluationsResponse, ListBatchEvaluationsErrorBody]`
- **Error**: `ListBatchEvaluationsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBatchEvaluationsResponse` | `amazon_bedrock/models/list_batch_evaluations_response.py` |
| `ListBatchEvaluationsErrorBody` | `amazon_bedrock/errors/list_batch_evaluations_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.evaluations.start_batch_evaluation

- **Route**: `POST /evaluations/batch-evaluate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_batch_evaluation(*, body: EvaluationsBatchEvaluateRequest | EvaluationsBatchEvaluateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartBatchEvaluationResponse`
- **Returns (raw)**: `ApiResult[StartBatchEvaluationResponse, StartBatchEvaluationErrorBody]`
- **Error**: `StartBatchEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationsBatchEvaluateRequest` | `amazon_bedrock/models/evaluations_batch_evaluate_request.py` |
| `EvaluationsBatchEvaluateRequestDict` | `amazon_bedrock/models/evaluations_batch_evaluate_request.py` |
| `StartBatchEvaluationResponse` | `amazon_bedrock/models/start_batch_evaluation_response.py` |
| `StartBatchEvaluationErrorBody` | `amazon_bedrock/errors/start_batch_evaluation_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

