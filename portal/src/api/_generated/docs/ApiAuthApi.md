# ApiAuthApi

All URIs are relative to _http://localhost_

| Method                                | HTTP request                      | Description                                                       |
| ------------------------------------- | --------------------------------- | ----------------------------------------------------------------- |
| [**getCurrentUser**](#getcurrentuser) | **GET** /api/auth/me              | Devuelve la información básica del usuario actual.                |
| [**googleCallback**](#googlecallback) | **GET** /api/auth/google/callback | Gestionar el callback de inicio de sesión de Google.              |
| [**googleLogin**](#googlelogin)       | **GET** /api/auth/google/login    | Redirigir al usuario a la pantalla de inicio de sesión de Google. |
| [**logout**](#logout)                 | **GET** /api/auth/logout          | Cerrar sesión.                                                    |

# **getCurrentUser**

> CurrentUser getCurrentUser()

### Example

```typescript
import { ApiAuthApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiAuthApi(configuration)

const { status, data } = await apiInstance.getCurrentUser()
```

### Parameters

This endpoint does not have any parameters.

### Return type

**CurrentUser**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details

| Status code | Description                                            | Response headers |
| ----------- | ------------------------------------------------------ | ---------------- |
| **200**     | OK                                                     | -                |
| **403**     | Prohibido. El usuario no tiene permisos suficientes.   | -                |
| **422**     | Token JWT malformado o inválido.                       | -                |
| **401**     | No autorizado. Token JWT ausente, inválido o expirado. | -                |
| **0**       | Default error response                                 | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **googleCallback**

> Error googleCallback()

Obtiene la información del usuario desde OAuth, crea una entrada para el usuario en la BD (si no existe), establece las cookies HTTP only con el JWT access token y redirecciona al home del portal web.

### Example

```typescript
import { ApiAuthApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiAuthApi(configuration)

const { status, data } = await apiInstance.googleCallback()
```

### Parameters

This endpoint does not have any parameters.

### Return type

**Error**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details

| Status code | Description            | Response headers |
| ----------- | ---------------------- | ---------------- |
| **302**     | Found                  | -                |
| **0**       | Default error response | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **googleLogin**

> Error googleLogin()

El parámetro next permite definir la ruta a la que se redirige el usuario cuando finaliza el proceso de autenticación.

### Example

```typescript
import { ApiAuthApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiAuthApi(configuration)

let next: string // (optional) (default to '/')

const { status, data } = await apiInstance.googleLogin(next)
```

### Parameters

| Name     | Type         | Description | Notes                      |
| -------- | ------------ | ----------- | -------------------------- |
| **next** | [**string**] |             | (optional) defaults to '/' |

### Return type

**Error**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details

| Status code | Description            | Response headers |
| ----------- | ---------------------- | ---------------- |
| **422**     | Unprocessable Content  | -                |
| **0**       | Default error response | -                |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **logout**

> logout()

Elimina las cookies de sesión.

### Example

```typescript
import { ApiAuthApi, Configuration } from './api'

const configuration = new Configuration()
const apiInstance = new ApiAuthApi(configuration)

const { status, data } = await apiInstance.logout()
```

### Parameters

This endpoint does not have any parameters.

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
