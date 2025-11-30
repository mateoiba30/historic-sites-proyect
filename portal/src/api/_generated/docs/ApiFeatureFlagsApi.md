# ApiFeatureFlagsApi

All URIs are relative to _http://localhost_

| Method                                                    | HTTP request                                  | Description                                                                 |
| --------------------------------------------------------- | --------------------------------------------- | --------------------------------------------------------------------------- |
| [**getPortalMaintenanceFlag**](#getportalmaintenanceflag) | **GET** /api/feature-flags/portal-maintenance | Devuelve el estado del flag portal_maintenance_mode para el portal público. |

# **getPortalMaintenanceFlag**

> FeatureFlagStatus getPortalMaintenanceFlag()

### Example

```typescript
import { ApiFeatureFlagsApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiFeatureFlagsApi(configuration)

const { status, data } = await apiInstance.getPortalMaintenanceFlag()
```

### Parameters

This endpoint does not have any parameters.

### Return type

**FeatureFlagStatus**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details

| Status code | Description            | Response headers |
| ----------- | ---------------------- | ---------------- |
| **200**     | OK                     | -                |
| **404**     | Not Found              | -                |
| **0**       | Default error response | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
