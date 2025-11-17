import { sitesApi } from '@/api'
import type { ApiSitesApiGetAllSitesRequest } from '@/api/_generated'
import { useQuery } from '@tanstack/vue-query'

export function getAllSitesQueryKey(params: ApiSitesApiGetAllSitesRequest) {
  return ['sites', params] as const
}

export function useGetAllSitesQuery(params: ApiSitesApiGetAllSitesRequest) {
  return useQuery({
    queryKey: getAllSitesQueryKey(params),
    queryFn: ({ queryKey }) => {
      const [, queryParams] = queryKey
      return sitesApi.getAllSites(queryParams)
    },
    select: (response) => response.data
  })
}
