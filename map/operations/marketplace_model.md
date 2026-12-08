<!-- Generated file — do not edit; regenerated with the SDK. -->

# MarketplaceModel — operations

Accessor: `client.marketplace_model` · Source: `amazon_bedrock/apis/marketplace_model.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.marketplace_model.create_marketplace_model_endpoint

- **Route**: `POST /marketplace-model/endpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_marketplace_model_endpoint(*, body: MarketplaceModelEndpointsRequest | MarketplaceModelEndpointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMarketplaceModelEndpointResponse`
- **Returns (raw)**: `ApiResult[CreateMarketplaceModelEndpointResponse, CreateMarketplaceModelEndpointErrorBody]`
- **Error**: `CreateMarketplaceModelEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MarketplaceModelEndpointsRequest` | `amazon_bedrock/models/marketplace_model_endpoints_request.py` |
| `MarketplaceModelEndpointsRequestDict` | `amazon_bedrock/models/marketplace_model_endpoints_request.py` |
| `CreateMarketplaceModelEndpointResponse` | `amazon_bedrock/models/create_marketplace_model_endpoint_response.py` |
| `CreateMarketplaceModelEndpointErrorBody` | `amazon_bedrock/errors/create_marketplace_model_endpoint_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.marketplace_model.delete_marketplace_model_endpoint

- **Route**: `DELETE /marketplace-model/endpoints/{endpointArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_marketplace_model_endpoint(endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_arn`
- **Params**: `endpoint_arn` — path `endpointArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMarketplaceModelEndpointErrorBody]`
- **Error**: `DeleteMarketplaceModelEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMarketplaceModelEndpointErrorBody` | `amazon_bedrock/errors/delete_marketplace_model_endpoint_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.marketplace_model.get_marketplace_model_endpoint

- **Route**: `GET /marketplace-model/endpoints/{endpointArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_marketplace_model_endpoint(endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_arn`
- **Params**: `endpoint_arn` — path `endpointArn`
- **Returns (parsed)**: `GetMarketplaceModelEndpointResponse`
- **Returns (raw)**: `ApiResult[GetMarketplaceModelEndpointResponse, GetMarketplaceModelEndpointErrorBody]`
- **Error**: `GetMarketplaceModelEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMarketplaceModelEndpointResponse` | `amazon_bedrock/models/get_marketplace_model_endpoint_response.py` |
| `GetMarketplaceModelEndpointErrorBody` | `amazon_bedrock/errors/get_marketplace_model_endpoint_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.marketplace_model.list_marketplace_model_endpoints

- **Route**: `GET /marketplace-model/endpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_marketplace_model_endpoints(*, max_results: int | None = None, next_token: str | None = None, model_source_identifier: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `model_source_identifier` — query `modelSourceIdentifier`
- **Returns (parsed)**: `ListMarketplaceModelEndpointsResponse`
- **Returns (raw)**: `ApiResult[ListMarketplaceModelEndpointsResponse, ListMarketplaceModelEndpointsErrorBody]`
- **Error**: `ListMarketplaceModelEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMarketplaceModelEndpointsResponse` | `amazon_bedrock/models/list_marketplace_model_endpoints_response.py` |
| `ListMarketplaceModelEndpointsErrorBody` | `amazon_bedrock/errors/list_marketplace_model_endpoints_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.marketplace_model.update_marketplace_model_endpoint

- **Route**: `PATCH /marketplace-model/endpoints/{endpointArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def update_marketplace_model_endpoint(endpoint_arn: str, *, body: MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint | MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_arn`
- **Params**: `endpoint_arn` — path `endpointArn` · `body` — JSON body
- **Returns (parsed)**: `UpdateMarketplaceModelEndpointResponse`
- **Returns (raw)**: `ApiResult[UpdateMarketplaceModelEndpointResponse, UpdateMarketplaceModelEndpointErrorBody]`
- **Error**: `UpdateMarketplaceModelEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint` | `amazon_bedrock/models/marketplace_model_endpoints_request_update_marketplace_model_endpoint.py` |
| `MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict` | `amazon_bedrock/models/marketplace_model_endpoints_request_update_marketplace_model_endpoint.py` |
| `UpdateMarketplaceModelEndpointResponse` | `amazon_bedrock/models/update_marketplace_model_endpoint_response.py` |
| `UpdateMarketplaceModelEndpointErrorBody` | `amazon_bedrock/errors/update_marketplace_model_endpoint_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

