import type { ApiSitesApiGetAllSitesRequest } from '@/api/_generated'
import type { MaybeRefOrGetter } from 'vue'

import { toValue } from 'vue'

import { useQuery } from '@tanstack/vue-query'

import { sitesApi } from '@/api'

export function getAllSitesQueryKey(
  params: MaybeRefOrGetter<ApiSitesApiGetAllSitesRequest>,
) {
  return ['sites', params] as const
}

export function useGetAllSitesQuery(
  params: MaybeRefOrGetter<ApiSitesApiGetAllSitesRequest>,
) {
  return useQuery({
    queryKey: getAllSitesQueryKey(params),
    queryFn: () => {
      return sitesApi.getAllSites(toValue(params))
    },
    select: (response) => response.data,
  })
}
