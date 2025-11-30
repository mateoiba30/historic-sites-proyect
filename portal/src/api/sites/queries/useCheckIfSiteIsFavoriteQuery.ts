import type { MaybeRefOrGetter } from 'vue'

import { toValue } from 'vue'

import { useQuery } from '@tanstack/vue-query'

import { sitesApi } from '@/api'
import { getCurrentUserQueryKey } from '@/api/auth'
import { useAuthStore } from '@/stores'
import { getSiteByIdQueryKey } from './useGetSiteByIdQuery'

export function getCheckIfSiteIsFavoriteQueryKey(
  siteId: MaybeRefOrGetter<number>,
) {
  return [
    ...getCurrentUserQueryKey(),
    ...getSiteByIdQueryKey(siteId),
    'isFavorite',
  ]
}

export function useCheckIfSiteIsFavoriteQuery(
  siteId: MaybeRefOrGetter<number>,
) {
  const authStore = useAuthStore()
  return useQuery({
    queryKey: getCheckIfSiteIsFavoriteQueryKey(siteId),
    queryFn: async () => {
      return (await sitesApi.checkIfSiteIsFavorite({ siteId: toValue(siteId) }))
        .data.is_favorite
    },
    enabled: () => authStore.isAuthenticated,
  })
}
