<!-- Generated file — do not edit; regenerated with the SDK. -->

# Recommendations — operations

Accessor: `client.recommendations` · Source: `amazon_bedrock/apis/recommendations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recommendations.delete_recommendation

- **Route**: `DELETE /recommendations/{recommendationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_recommendation(recommendation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `recommendation_id`
- **Params**: `recommendation_id` — path `recommendationId`
- **Returns (parsed)**: `DeleteRecommendationResponse`
- **Returns (raw)**: `ApiResult[DeleteRecommendationResponse, DeleteRecommendationErrorBody]`
- **Error**: `DeleteRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecommendationResponse` | `amazon_bedrock/models/delete_recommendation_response.py` |
| `DeleteRecommendationErrorBody` | `amazon_bedrock/errors/delete_recommendation_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.recommendations.get_recommendation

- **Route**: `GET /recommendations/{recommendationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_recommendation(recommendation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `recommendation_id`
- **Params**: `recommendation_id` — path `recommendationId`
- **Returns (parsed)**: `GetRecommendationResponse`
- **Returns (raw)**: `ApiResult[GetRecommendationResponse, GetRecommendationErrorBody]`
- **Error**: `GetRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRecommendationResponse` | `amazon_bedrock/models/get_recommendation_response.py` |
| `GetRecommendationErrorBody` | `amazon_bedrock/errors/get_recommendation_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.recommendations.list_recommendations

- **Route**: `GET /recommendations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_recommendations(*, max_results: int | None = None, next_token: str | None = None, status: StatusListRecommendationsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `status` — query
- **Returns (parsed)**: `ListRecommendationsResponse`
- **Returns (raw)**: `ApiResult[ListRecommendationsResponse, ListRecommendationsErrorBody]`
- **Error**: `ListRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListRecommendationsOrStr` | `amazon_bedrock/models/enums/status_list_recommendations.py` |
| `ListRecommendationsResponse` | `amazon_bedrock/models/list_recommendations_response.py` |
| `ListRecommendationsErrorBody` | `amazon_bedrock/errors/list_recommendations_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.recommendations.start_recommendation

- **Route**: `POST /recommendations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_recommendation(*, body: RecommendationsRequest | RecommendationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartRecommendationResponse`
- **Returns (raw)**: `ApiResult[StartRecommendationResponse, StartRecommendationErrorBody]`
- **Error**: `StartRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecommendationsRequest` | `amazon_bedrock/models/recommendations_request.py` |
| `RecommendationsRequestDict` | `amazon_bedrock/models/recommendations_request.py` |
| `StartRecommendationResponse` | `amazon_bedrock/models/start_recommendation_response.py` |
| `StartRecommendationErrorBody` | `amazon_bedrock/errors/start_recommendation_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

