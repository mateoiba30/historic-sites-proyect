import type { ApiSitesApiGetFavoriteSitesRequest } from '@/api/_generated'
import type { MaybeRefOrGetter } from 'vue'

import { toValue } from 'vue'

import { useQuery } from '@tanstack/vue-query'

import { sitesApi } from '@/api'
import { getCurrentUserQueryKey } from '@/api/auth'
import { useAuthStore } from '@/stores'

export function getFavoriteSitesQueryKey(
  params: MaybeRefOrGetter<ApiSitesApiGetFavoriteSitesRequest>,
) {
  return [...getCurrentUserQueryKey(), 'sites', 'favorites', params] as const
}

export function useGetFavoriteSitesQuery(
  params: MaybeRefOrGetter<ApiSitesApiGetFavoriteSitesRequest>,
) {
  const authStore = useAuthStore()

  return useQuery({
    queryKey: getFavoriteSitesQueryKey(params),
    queryFn: () => {
      return sitesApi.getFavoriteSites(toValue(params))
    },
    select: (response) => response.data,
    enabled: () => authStore.isAuthenticated,
  })
}
