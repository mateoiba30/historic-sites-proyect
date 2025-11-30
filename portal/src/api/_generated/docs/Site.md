# Site

## Properties

| Name                    | Type                                       | Description | Notes                             |
| ----------------------- | ------------------------------------------ | ----------- | --------------------------------- |
| **id**                  | **number**                                 |             | [readonly] [default to undefined] |
| **name**                | **string**                                 |             | [default to undefined]            |
| **short_description**   | **string**                                 |             | [default to undefined]            |
| **full_description**    | **string**                                 |             | [default to undefined]            |
| **city**                | **string**                                 |             | [default to undefined]            |
| **province**            | **string**                                 |             | [readonly] [default to undefined] |
| **lat**                 | **number**                                 |             | [readonly] [default to undefined] |
| **lon**                 | **number**                                 |             | [readonly] [default to undefined] |
| **tags**                | [**Array&lt;Tag&gt;**](Tag.md)             |             | [readonly] [default to undefined] |
| **conservation_status** | **string**                                 |             | [default to undefined]            |
| **images**              | [**Array&lt;SiteImage&gt;**](SiteImage.md) |             | [readonly] [default to undefined] |
| **created_at**          | **string**                                 |             | [readonly] [default to undefined] |
| **updated_at**          | **string**                                 |             | [readonly] [default to undefined] |
| **rating_avg**          | **number**                                 |             | [readonly] [default to undefined] |
| **rating_amount**       | **number**                                 |             | [readonly] [default to undefined] |
| **cover_image_url**     | **string**                                 |             | [readonly] [default to undefined] |

## Example

```typescript
import { Site } from './api'

const instance: Site = {
  id,
  name,
  short_description,
  full_description,
  city,
  province,
  lat,
  lon,
  tags,
  conservation_status,
  images,
  created_at,
  updated_at,
  rating_avg,
  rating_amount,
  cover_image_url,
}
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
