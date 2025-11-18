import { ApiAuthApi, ApiProvincesApi, ApiSitesApi, ApiTagsApi, Configuration } from './_generated'

const configuration = new Configuration({
  basePath: import.meta.env.VITE_API_BASE_URL,
  baseOptions: {
    withCredentials: true,
  },
})

export const authApi = new ApiAuthApi(configuration)
export const sitesApi = new ApiSitesApi(configuration)
export const provincesApi = new ApiProvincesApi(configuration)
export const tagsApi= new ApiTagsApi(configuration)
