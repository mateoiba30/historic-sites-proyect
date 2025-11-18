# Site


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** |  | [optional] [default to undefined]
**name** | **string** |  | [default to undefined]
**short_description** | **string** |  | [default to undefined]
**full_description** | **string** |  | [default to undefined]
**city** | **string** |  | [default to undefined]
**province** | **any** |  | [optional] [readonly] [default to undefined]
**lat** | **any** |  | [optional] [readonly] [default to undefined]
**lon** | **any** |  | [optional] [readonly] [default to undefined]
**tags** | [**Array&lt;Tag&gt;**](Tag.md) |  | [optional] [readonly] [default to undefined]
**conservation_status** | **string** |  | [default to undefined]
**images** | [**Array&lt;SiteImage&gt;**](SiteImage.md) |  | [optional] [readonly] [default to undefined]
**created_at** | **string** |  | [optional] [default to undefined]
**updated_at** | **string** |  | [optional] [default to undefined]
**rating_avg** | **any** |  | [optional] [readonly] [default to undefined]
**rating_amount** | **any** |  | [optional] [readonly] [default to undefined]
**cover_image_url** | **any** |  | [optional] [readonly] [default to undefined]

## Example

```typescript
import { Site } from './api';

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
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
