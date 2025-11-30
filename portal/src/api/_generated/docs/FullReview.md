# FullReview

## Properties

| Name                 | Type       | Description | Notes                             |
| -------------------- | ---------- | ----------- | --------------------------------- |
| **id**               | **number** |             | [readonly] [default to undefined] |
| **rating**           | **number** |             | [default to undefined]            |
| **content**          | **string** |             | [default to undefined]            |
| **status**           | **string** |             | [readonly] [default to undefined] |
| **rejection_reason** | **string** |             | [optional] [default to undefined] |
| **created_at**       | **string** |             | [readonly] [default to undefined] |
| **site_id**          | **number** |             | [readonly] [default to undefined] |

## Example

```typescript
import { FullReview } from './api'

const instance: FullReview = {
  id,
  rating,
  content,
  status,
  rejection_reason,
  created_at,
  site_id,
}
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
