# ApiSitesApi

All URIs are relative to _http://localhost_

| Method                                                  | HTTP request                              | Description                                                          |
| ------------------------------------------------------- | ----------------------------------------- | -------------------------------------------------------------------- |
| [**addSiteToFavorites**](#addsitetofavorites)           | **POST** /api/sites/favorites/{site_id}   | Marcar un sitio histórico como favorito.                             |
| [**checkIfSiteIsFavorite**](#checkifsiteisfavorite)     | **GET** /api/sites/favorites/{site_id}/me | Verificar si un sitio histórico es favorito del usuario autenticado. |
| [**getAllSites**](#getallsites)                         | **GET** /api/sites/                       | Obtener un listado de sitios históricos filtrado y paginado.         |
| [**getFavoriteSites**](#getfavoritesites)               | **GET** /api/sites/favorites              | Obtener los sitios favoritos de un usuario.                          |
| [**getSiteById**](#getsitebyid)                         | **GET** /api/sites/{site_id}              | Obtener un sitio histórico por su ID.                                |
| [**removeSiteFromFavorites**](#removesitefromfavorites) | **DELETE** /api/sites/favorites/{site_id} | Desmarcar un sitio histórico como favorito.                          |

# **addSiteToFavorites**

> addSiteToFavorites()

### Example

```typescript
import { ApiSitesApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiSitesApi(configuration)

let siteId: number // (default to undefined)

const { status, data } = await apiInstance.addSiteToFavorites(siteId)
```

### Parameters

| Name       | Type         | Description | Notes                 |
| ---------- | ------------ | ----------- | --------------------- |
| **siteId** | [**number**] |             | defaults to undefined |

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
| **500**     | Internal Server Error                                  | -                |
| **404**     | Not Found                                              | -                |
| **403**     | Prohibido. El usuario no tiene permisos suficientes.   | -                |
| **422**     | Token JWT malformado o inválido.                       | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **checkIfSiteIsFavorite**

> CheckIfSiteIsFavorite checkIfSiteIsFavorite()

### Example

```typescript
import { ApiSitesApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiSitesApi(configuration)

let siteId: number // (default to undefined)

const { status, data } = await apiInstance.checkIfSiteIsFavorite(siteId)
```

### Parameters

| Name       | Type         | Description | Notes                 |
| ---------- | ------------ | ----------- | --------------------- |
| **siteId** | [**number**] |             | defaults to undefined |

### Return type

**CheckIfSiteIsFavorite**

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

# **getAllSites**

> SitesListResponse getAllSites()

### Example

```typescript
import { ApiSitesApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiSitesApi(configuration)

let nameOrDescription: string // (optional) (default to undefined)
let city: string // (optional) (default to undefined)
let province: number // (optional) (default to undefined)
let tags: Array<number> // (optional) (default to undefined)
let orderBy:
  | 'rating-5-1'
  | 'rating-1-5'
  | 'latest'
  | 'oldest'
  | 'most_viewed'
  | 'name_asc'
  | 'name_desc' // (optional) (default to undefined)
let lat: number // (optional) (default to undefined)
let lon: number // (optional) (default to undefined)
let radius: number // (optional) (default to undefined)
let favorite: boolean // (optional) (default to false)
let page: number // (optional) (default to 1)
let perPage: number // (optional) (default to 10)

const { status, data } = await apiInstance.getAllSites(
  nameOrDescription,
  city,
  province,
  tags,
  orderBy,
  lat,
  lon,
  radius,
  favorite,
  page,
  perPage,
)
```

### Parameters

| Name                  | Type                      | Description          | Notes                            |
| --------------------- | ------------------------- | -------------------- | -------------------------------- | ---------------- | --------------------- | ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | -------------------------------- |
| **nameOrDescription** | [**string**]              |                      | (optional) defaults to undefined |
| **city**              | [**string**]              |                      | (optional) defaults to undefined |
| **province**          | [**number**]              |                      | (optional) defaults to undefined |
| **tags**              | **Array&lt;number&gt;**   |                      | (optional) defaults to undefined |
| **orderBy**           | [\*\*&#39;rating-5-1&#39; | &#39;rating-1-5&#39; | &#39;latest&#39;                 | &#39;oldest&#39; | &#39;most_viewed&#39; | &#39;name_asc&#39; | &#39;name_desc&#39;**]**Array<&#39;rating-5-1&#39; &#124; &#39;rating-1-5&#39; &#124; &#39;latest&#39; &#124; &#39;oldest&#39; &#124; &#39;most_viewed&#39; &#124; &#39;name_asc&#39; &#124; &#39;name_desc&#39;>\*\* |     | (optional) defaults to undefined |
| **lat**               | [**number**]              |                      | (optional) defaults to undefined |
| **lon**               | [**number**]              |                      | (optional) defaults to undefined |
| **radius**            | [**number**]              |                      | (optional) defaults to undefined |
| **favorite**          | [**boolean**]             |                      | (optional) defaults to false     |
| **page**              | [**number**]              |                      | (optional) defaults to 1         |
| **perPage**           | [**number**]              |                      | (optional) defaults to 10        |

### Return type

**SitesListResponse**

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
| **400**     | Bad Request            | -                |
| **0**       | Default error response | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getFavoriteSites**

> SitesListResponse getFavoriteSites()

### Example

```typescript
import { ApiSitesApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiSitesApi(configuration)

let page: number // (default to undefined)
let perPage: number // (default to undefined)

const { status, data } = await apiInstance.getFavoriteSites(page, perPage)
```

### Parameters

| Name        | Type         | Description | Notes                 |
| ----------- | ------------ | ----------- | --------------------- |
| **page**    | [**number**] |             | defaults to undefined |
| **perPage** | [**number**] |             | defaults to undefined |

### Return type

**SitesListResponse**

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
| **404**     | Not Found                                              | -                |
| **403**     | Prohibido. El usuario no tiene permisos suficientes.   | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **getSiteById**

> Site getSiteById()

### Example

```typescript
import { ApiSitesApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiSitesApi(configuration)

let siteId: number // (default to undefined)
let fingerprint: string // (default to undefined)

const { status, data } = await apiInstance.getSiteById(siteId, fingerprint)
```

### Parameters

| Name            | Type         | Description | Notes                 |
| --------------- | ------------ | ----------- | --------------------- |
| **siteId**      | [**number**] |             | defaults to undefined |
| **fingerprint** | [**string**] |             | defaults to undefined |

### Return type

**Site**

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
| **0**       | Default error response | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **removeSiteFromFavorites**

> removeSiteFromFavorites()

### Example

```typescript
import { ApiSitesApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiSitesApi(configuration)

let siteId: number // (default to undefined)

const { status, data } = await apiInstance.removeSiteFromFavorites(siteId)
```

### Parameters

| Name       | Type         | Description | Notes                 |
| ---------- | ------------ | ----------- | --------------------- |
| **siteId** | [**number**] |             | defaults to undefined |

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
| **500**     | Internal Server Error                                  | -                |
| **404**     | Not Found                                              | -                |
| **403**     | Prohibido. El usuario no tiene permisos suficientes.   | -                |
| **422**     | Token JWT malformado o inválido.                       | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
