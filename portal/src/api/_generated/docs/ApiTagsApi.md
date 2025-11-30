# ApiTagsApi

All URIs are relative to _http://localhost_

| Method                        | HTTP request       | Description                                                |
| ----------------------------- | ------------------ | ---------------------------------------------------------- |
| [**getAllTags**](#getalltags) | **GET** /api/tags/ | Obtener todos los tags activos disponibles con paginación. |

# **getAllTags**

> TagsListResponse getAllTags()

### Example

```typescript
import { ApiTagsApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiTagsApi(configuration)

let page: number // (optional) (default to 1)
let perPage: number // (optional) (default to 10)

const { status, data } = await apiInstance.getAllTags(page, perPage)
```

### Parameters

| Name        | Type         | Description | Notes                     |
| ----------- | ------------ | ----------- | ------------------------- |
| **page**    | [**number**] |             | (optional) defaults to 1  |
| **perPage** | [**number**] |             | (optional) defaults to 10 |

### Return type

**TagsListResponse**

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
