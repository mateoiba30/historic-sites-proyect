# PartialReview

## Properties

| Name           | Type                              | Description | Notes                             |
| -------------- | --------------------------------- | ----------- | --------------------------------- |
| **id**         | **number**                        |             | [readonly] [default to undefined] |
| **rating**     | **number**                        |             | [default to undefined]            |
| **content**    | **string**                        |             | [default to undefined]            |
| **created_at** | **string**                        |             | [readonly] [default to undefined] |
| **user**       | [**CurrentUser**](CurrentUser.md) |             | [readonly] [default to undefined] |

## Example

```typescript
import { PartialReview } from './api'

const instance: PartialReview = {
  id,
  rating,
  content,
  created_at,
  user,
}
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
