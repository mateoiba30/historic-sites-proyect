# ApiReviewsApi

All URIs are relative to _http://localhost_

| Method                                                          | HTTP request                                        | Description                                                                                                             |
| --------------------------------------------------------------- | --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| [**createReview**](#createreview)                               | **POST** /api/sites/{site_id}/reviews               | Crear una nueva reseña para un sitio histórico.                                                                         |
| [**deleteReview**](#deletereview)                               | **DELETE** /api/sites/{site_id}/reviews/{review_id} | Eliminar una reseña por su ID y el ID del sitio.                                                                        |
| [**getAllReviews**](#getallreviews)                             | **GET** /api/sites/{site_id}/reviews                | Obtiene una lista paginada de reseñas aprobadas para un sitio histórico específico.                                     |
| [**getCurrentUserReviewForSite**](#getcurrentuserreviewforsite) | **GET** /api/sites/{site_id}/reviews/me             | Devuelve la reseña del usuario para el sitio.                                                                           |
| [**getMyReviews**](#getmyreviews)                               | **GET** /api/sites/me/reviews                       | Obtiene una lista de reseñas creadas por el usuario autenticado.                                                        |
| [**updateReview**](#updatereview)                               | **PUT** /api/sites/{site_id}/reviews/{review_id}    | Actualizar una reseña por su ID y el ID del sitio. Permite actualizar el comentario (content) y las estrellas (rating). |

# **createReview**

> FullReview createReview(createReview)

### Example

```typescript
import { ApiReviewsApi, Configuration, CreateReview } from './api'

const configuration = new Configuration()
const apiInstance = new ApiReviewsApi(configuration)

let siteId: number // (default to undefined)
let createReview: CreateReview //

const { status, data } = await apiInstance.createReview(siteId, createReview)
```

### Parameters

| Name             | Type             | Description | Notes                 |
| ---------------- | ---------------- | ----------- | --------------------- |
| **createReview** | **CreateReview** |             |                       |
| **siteId**       | [**number**]     |             | defaults to undefined |

### Return type

**FullReview**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details

| Status code | Description                                            | Response headers |
| ----------- | ------------------------------------------------------ | ---------------- |
| **422**     | Token JWT malformado o inválido.                       | -                |
| **201**     | Created                                                | -                |
| **500**     | Internal Server Error                                  | -                |
| **404**     | Not Found                                              | -                |
| **403**     | Forbidden                                              | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deleteReview**

> deleteReview()

### Example

```typescript
import { ApiReviewsApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiReviewsApi(configuration)

let siteId: number // (default to undefined)
let reviewId: string // (default to undefined)

const { status, data } = await apiInstance.deleteReview(siteId, reviewId)
```

### Parameters

| Name         | Type         | Description | Notes                 |
| ------------ | ------------ | ----------- | --------------------- |
| **siteId**   | [**number**] |             | defaults to undefined |
| **reviewId** | [**string**] |             | defaults to undefined |

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details

| Status code | Description                                            | Response headers |
| ----------- | ------------------------------------------------------ | ---------------- |
| **204**     | No Content                                             | -                |
| **403**     | Prohibido. El usuario no tiene permisos suficientes.   | -                |
| **422**     | Token JWT malformado o inválido.                       | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getAllReviews**

> ReviewsListResponse getAllReviews()

### Example

```typescript
import { ApiReviewsApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiReviewsApi(configuration)

let siteId: number // (default to undefined)
let page: number // (optional) (default to 1)
let perPage: number // (optional) (default to 10)
let orderBy: string // (optional) (default to 'created_at')
let orderType: 'asc' | 'desc' // (optional) (default to 'desc')

const { status, data } = await apiInstance.getAllReviews(
  siteId,
  page,
  perPage,
  orderBy,
  orderType,
)
```

### Parameters

| Name          | Type               | Description                                                       | Notes                               |
| ------------- | ------------------ | ----------------------------------------------------------------- | ----------------------------------- | ----------------------------- |
| **siteId**    | [**number**]       |                                                                   | defaults to undefined               |
| **page**      | [**number**]       |                                                                   | (optional) defaults to 1            |
| **perPage**   | [**number**]       |                                                                   | (optional) defaults to 10           |
| **orderBy**   | [**string**]       |                                                                   | (optional) defaults to 'created_at' |
| **orderType** | [\*\*&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>\*\* |                                     | (optional) defaults to 'desc' |

### Return type

**ReviewsListResponse**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details

| Status code | Description            | Response headers |
| ----------- | ---------------------- | ---------------- |
| **422**     | Unprocessable Content  | -                |
| **200**     | OK                     | -                |
| **500**     | Internal Server Error  | -                |
| **404**     | Not Found              | -                |
| **400**     | Bad Request            | -                |
| **0**       | Default error response | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getCurrentUserReviewForSite**

> FullReview getCurrentUserReviewForSite()

### Example

```typescript
import { ApiReviewsApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiReviewsApi(configuration)

let siteId: number // (default to undefined)

const { status, data } = await apiInstance.getCurrentUserReviewForSite(siteId)
```

### Parameters

| Name       | Type         | Description | Notes                 |
| ---------- | ------------ | ----------- | --------------------- |
| **siteId** | [**number**] |             | defaults to undefined |

### Return type

**FullReview**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details

| Status code | Description                                            | Response headers |
| ----------- | ------------------------------------------------------ | ---------------- |
| **200**     | OK                                                     | -                |
| **404**     | Not Found                                              | -                |
| **403**     | Prohibido. El usuario no tiene permisos suficientes.   | -                |
| **422**     | Token JWT malformado o inválido.                       | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getMyReviews**

> UserReviewsListResponse getMyReviews()

### Example

```typescript
import { ApiReviewsApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiReviewsApi(configuration)

let page: number // (optional) (default to 1)
let perPage: number // (optional) (default to 10)
let orderBy: string // (optional) (default to 'created_at')
let orderType: 'asc' | 'desc' // (optional) (default to 'desc')

const { status, data } = await apiInstance.getMyReviews(
  page,
  perPage,
  orderBy,
  orderType,
)
```

### Parameters

| Name          | Type               | Description                                                       | Notes                               |
| ------------- | ------------------ | ----------------------------------------------------------------- | ----------------------------------- | ----------------------------- |
| **page**      | [**number**]       |                                                                   | (optional) defaults to 1            |
| **perPage**   | [**number**]       |                                                                   | (optional) defaults to 10           |
| **orderBy**   | [**string**]       |                                                                   | (optional) defaults to 'created_at' |
| **orderType** | [\*\*&#39;asc&#39; | &#39;desc&#39;**]**Array<&#39;asc&#39; &#124; &#39;desc&#39;>\*\* |                                     | (optional) defaults to 'desc' |

### Return type

**UserReviewsListResponse**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details

| Status code | Description                                            | Response headers |
| ----------- | ------------------------------------------------------ | ---------------- |
| **422**     | Token JWT malformado o inválido.                       | -                |
| **200**     | OK                                                     | -                |
| **500**     | Internal Server Error                                  | -                |
| **403**     | Prohibido. El usuario no tiene permisos suficientes.   | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **updateReview**

> FullReview updateReview(updateReview)

### Example

```typescript
import { ApiReviewsApi, Configuration, UpdateReview } from './api'

const configuration = new Configuration()
const apiInstance = new ApiReviewsApi(configuration)

let siteId: number // (default to undefined)
let reviewId: string // (default to undefined)
let updateReview: UpdateReview //

const { status, data } = await apiInstance.updateReview(
  siteId,
  reviewId,
  updateReview,
)
```

### Parameters

| Name             | Type             | Description | Notes                 |
| ---------------- | ---------------- | ----------- | --------------------- |
| **updateReview** | **UpdateReview** |             |                       |
| **siteId**       | [**number**]     |             | defaults to undefined |
| **reviewId**     | [**string**]     |             | defaults to undefined |

### Return type

**FullReview**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details

| Status code | Description                                            | Response headers |
| ----------- | ------------------------------------------------------ | ---------------- |
| **422**     | Token JWT malformado o inválido.                       | -                |
| **200**     | OK                                                     | -                |
| **500**     | Internal Server Error                                  | -                |
| **404**     | Not Found                                              | -                |
| **403**     | Forbidden                                              | -                |
| **400**     | Bad Request                                            | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
