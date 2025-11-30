# ModelError

## Properties

| Name        | Type                        | Description   | Notes                             |
| ----------- | --------------------------- | ------------- | --------------------------------- |
| **code**    | **number**                  | Error code    | [optional] [default to undefined] |
| **status**  | **string**                  | Error name    | [optional] [default to undefined] |
| **message** | **string**                  | Error message | [optional] [default to undefined] |
| **errors**  | **{ [key: string]: any; }** | Errors        | [optional] [default to undefined] |

## Example

```typescript
import { ModelError } from './api'

const instance: ModelError = {
  code,
  status,
  message,
  errors,
}
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
