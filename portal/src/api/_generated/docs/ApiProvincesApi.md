# ApiProvincesApi

All URIs are relative to _http://localhost_

| Method                                  | HTTP request            | Description                                              |
| --------------------------------------- | ----------------------- | -------------------------------------------------------- |
| [**getAllProvinces**](#getallprovinces) | **GET** /api/provinces/ | Obtener todas las provincias disponibles con paginación. |

# **getAllProvinces**

> ProvincesListResponse getAllProvinces()

### Example

```typescript
import { ApiProvincesApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiProvincesApi(configuration)

let page: number // (optional) (default to 1)
let perPage: number // (optional) (default to 10)

const { status, data } = await apiInstance.getAllProvinces(page, perPage)
```

### Parameters

| Name        | Type         | Description | Notes                     |
| ----------- | ------------ | ----------- | ------------------------- |
| **page**    | [**number**] |             | (optional) defaults to 1  |
| **perPage** | [**number**] |             | (optional) defaults to 10 |

### Return type

**ProvincesListResponse**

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
| **404**     | Not Found              | -                |
| **500**     | Internal Server Error  | -                |
| **0**       | Default error response | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
