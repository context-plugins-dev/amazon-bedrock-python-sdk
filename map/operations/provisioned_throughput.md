<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProvisionedThroughput — operations

Accessor: `client.provisioned_throughput` · Source: `amazon_bedrock/apis/provisioned_throughput.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.provisioned_throughput.create_provisioned_model_throughput2

- **Route**: `POST /provisioned-model-throughput`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_provisioned_model_throughput2(*, body: ProvisionedModelThroughputRequest | ProvisionedModelThroughputRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateProvisionedModelThroughputResponse`
- **Returns (raw)**: `ApiResult[CreateProvisionedModelThroughputResponse, CreateProvisionedModelThroughput2ErrorBody]`
- **Error**: `CreateProvisionedModelThroughput2ErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisionedModelThroughputRequest` | `amazon_bedrock/models/provisioned_model_throughput_request.py` |
| `ProvisionedModelThroughputRequestDict` | `amazon_bedrock/models/provisioned_model_throughput_request.py` |
| `CreateProvisionedModelThroughputResponse` | `amazon_bedrock/models/create_provisioned_model_throughput_response.py` |
| `CreateProvisionedModelThroughput2ErrorBody` | `amazon_bedrock/errors/create_provisioned_model_throughput2_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.provisioned_throughput.list_provisioned_model_throughputs2

- **Route**: `GET /provisioned-model-throughputs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_provisioned_model_throughputs2(*, creation_time_after: RFC3339DateTime | None = None, creation_time_before: RFC3339DateTime | None = None, status_equals: StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr | None = None, model_arn_equals: str | None = None, name_contains: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `creation_time_after` — query `creationTimeAfter` · `creation_time_before` — query `creationTimeBefore` · `status_equals` — query `statusEquals` · `model_arn_equals` — query `modelArnEquals` · `name_contains` — query `nameContains` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListProvisionedModelThroughputsResponse`
- **Returns (raw)**: `ApiResult[ListProvisionedModelThroughputsResponse, ListProvisionedModelThroughputs2ErrorBody]`
- **Error**: `ListProvisionedModelThroughputs2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr` | `amazon_bedrock/models/enums/status_equals_amazon_bedrock_provisioned_model_throughput_api.py` |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListProvisionedModelThroughputsResponse` | `amazon_bedrock/models/list_provisioned_model_throughputs_response.py` |
| `ListProvisionedModelThroughputs2ErrorBody` | `amazon_bedrock/errors/list_provisioned_model_throughputs2_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

