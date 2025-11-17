import { sitesApi } from '@/api'
import type { ApiSitesApiGetAllSitesRequest } from '@/api/_generated'
import { useQuery } from '@tanstack/vue-query'

export function getAllSitesQueryKey(params: ApiSitesApiGetAllSitesRequest) {
  return ['sites', params] as const
}

export function useGetAllSitesQuery(params: ApiSitesApiGetAllSitesRequest) {
  return useQuery({
    queryKey: getAllSitesQueryKey(params),
    queryFn: () => {
      return sitesApi.getAllSites(params)
    },
    select: (response) => response.data,
  })
}
