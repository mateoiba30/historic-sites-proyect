# SiteInsertArgs

## Properties

| Name                    | Type                                       | Description | Notes                             |
| ----------------------- | ------------------------------------------ | ----------- | --------------------------------- |
| **name**                | **string**                                 |             | [default to undefined]            |
| **short_description**   | **string**                                 |             | [default to undefined]            |
| **full_description**    | **string**                                 |             | [default to undefined]            |
| **conservation_status** | **string**                                 |             | [default to undefined]            |
| **inauguration_date**   | **number**                                 |             | [default to undefined]            |
| **category_id**         | **number**                                 |             | [default to undefined]            |
| **is_visible**          | **boolean**                                |             | [default to undefined]            |
| **tags_ids**            | **Array&lt;number&gt;**                    |             | [default to undefined]            |
| **lat**                 | **number**                                 |             | [default to undefined]            |
| **lng**                 | **number**                                 |             | [default to undefined]            |
| **province_id**         | **number**                                 |             | [default to undefined]            |
| **city**                | **string**                                 |             | [default to undefined]            |
| **images**              | [**Array&lt;SiteImage&gt;**](SiteImage.md) |             | [optional] [default to undefined] |

## Example

```typescript
import { SiteInsertArgs } from './api'

const instance: SiteInsertArgs = {
  name,
  short_description,
  full_description,
  conservation_status,
  inauguration_date,
  category_id,
  is_visible,
  tags_ids,
  lat,
  lng,
  province_id,
  city,
  images,
}
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
