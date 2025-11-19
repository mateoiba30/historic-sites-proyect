# ApiReviewsApi

All URIs are relative to *http://localhost*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**apiSitesSiteIdReviewsGet**](#apisitessiteidreviewsget) | **GET** /api/sites/{site_id}/reviews | Obtiene una lista paginada de reseñas para un sitio histórico específico.|
|[**apiSitesSiteIdReviewsPost**](#apisitessiteidreviewspost) | **POST** /api/sites/{site_id}/reviews | Crear una nueva reseña para un sitio histórico.|
|[**apiSitesSiteIdReviewsReviewIdDelete**](#apisitessiteidreviewsreviewiddelete) | **DELETE** /api/sites/{site_id}/reviews/{review_id} | Eliminar una reseña por su ID y el ID del sitio.|
|[**apiSitesSiteIdReviewsReviewIdGet**](#apisitessiteidreviewsreviewidget) | **GET** /api/sites/{site_id}/reviews/{review_id} | Obtener una reseña por su ID y el ID del sitio.|

# **apiSitesSiteIdReviewsGet**
> ReviewsListResponse apiSitesSiteIdReviewsGet()


### Example

```typescript
import {
    ApiReviewsApi,
    Configuration
} from './api';

const configuration = new Configuration();
const apiInstance = new ApiReviewsApi(configuration);

let siteId: number; // (default to undefined)
let page: number; // (optional) (default to 1)
let perPage: number; // (optional) (default to 10)

const { status, data } = await apiInstance.apiSitesSiteIdReviewsGet(
    siteId,
    page,
    perPage
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **siteId** | [**number**] |  | defaults to undefined|
| **page** | [**number**] |  | (optional) defaults to 1|
| **perPage** | [**number**] |  | (optional) defaults to 10|


### Return type

**ReviewsListResponse**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**422** | Token JWT malformado o inválido. |  -  |
|**200** | OK |  -  |
|**500** | Internal Server Error |  -  |
|**404** | Not Found |  -  |
|**400** | Bad Request |  -  |
|**403** | Prohibido. El usuario no tiene permisos suficientes. |  -  |
|**401** | No autorizado. Token JWT ausente, inválido o expirado. |  -  |
|**0** | Default error response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **apiSitesSiteIdReviewsPost**
> Review apiSitesSiteIdReviewsPost(reviewCreate)


### Example

```typescript
import {
    ApiReviewsApi,
    Configuration,
    ReviewCreate
} from './api';

const configuration = new Configuration();
const apiInstance = new ApiReviewsApi(configuration);

let siteId: number; // (default to undefined)
let reviewCreate: ReviewCreate; //

const { status, data } = await apiInstance.apiSitesSiteIdReviewsPost(
    siteId,
    reviewCreate
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **reviewCreate** | **ReviewCreate**|  | |
| **siteId** | [**number**] |  | defaults to undefined|


### Return type

**Review**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**422** | Token JWT malformado o inválido. |  -  |
|**201** | Created |  -  |
|**500** | Internal Server Error |  -  |
|**404** | Not Found |  -  |
|**403** | Prohibido. El usuario no tiene permisos suficientes. |  -  |
|**401** | No autorizado. Token JWT ausente, inválido o expirado. |  -  |
|**0** | Default error response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **apiSitesSiteIdReviewsReviewIdDelete**
> apiSitesSiteIdReviewsReviewIdDelete()


### Example

```typescript
import {
    ApiReviewsApi,
    Configuration
} from './api';

const configuration = new Configuration();
const apiInstance = new ApiReviewsApi(configuration);

let siteId: number; // (default to undefined)
let reviewId: string; // (default to undefined)

const { status, data } = await apiInstance.apiSitesSiteIdReviewsReviewIdDelete(
    siteId,
    reviewId
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **siteId** | [**number**] |  | defaults to undefined|
| **reviewId** | [**string**] |  | defaults to undefined|


### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | No Content |  -  |
|**403** | Prohibido. El usuario no tiene permisos suficientes. |  -  |
|**422** | Token JWT malformado o inválido. |  -  |
|**401** | No autorizado. Token JWT ausente, inválido o expirado. |  -  |
|**0** | Default error response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **apiSitesSiteIdReviewsReviewIdGet**
> Review apiSitesSiteIdReviewsReviewIdGet()


### Example

```typescript
import {
    ApiReviewsApi,
    Configuration
} from './api';

const configuration = new Configuration();
const apiInstance = new ApiReviewsApi(configuration);

let siteId: number; // (default to undefined)
let reviewId: string; // (default to undefined)

const { status, data } = await apiInstance.apiSitesSiteIdReviewsReviewIdGet(
    siteId,
    reviewId
);
```

### Parameters

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **siteId** | [**number**] |  | defaults to undefined|
| **reviewId** | [**string**] |  | defaults to undefined|


### Return type

**Review**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | OK |  -  |
|**500** | Internal Server Error |  -  |
|**403** | Forbidden |  -  |
|**404** | Not Found |  -  |
|**422** | Token JWT malformado o inválido. |  -  |
|**401** | No autorizado. Token JWT ausente, inválido o expirado. |  -  |
|**0** | Default error response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

