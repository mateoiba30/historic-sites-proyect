# ErrorDetail

## Properties

| Name        | Type                        | Description | Notes                             |
| ----------- | --------------------------- | ----------- | --------------------------------- |
| **code**    | **string**                  |             | [default to undefined]            |
| **message** | **string**                  |             | [default to undefined]            |
| **details** | **{ [key: string]: any; }** |             | [optional] [default to undefined] |

## Example

```typescript
import { ErrorDetail } from './api'

const instance: ErrorDetail = {
  code,
  message,
  details,
}
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
