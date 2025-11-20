import { sitesApi } from '@/api'
import { getCurrentUserQueryKey } from '@/api/auth'
import { useQuery } from '@tanstack/vue-query'
import { toValue, type MaybeRefOrGetter } from 'vue'
import { getSiteByIdQueryKey } from './useGetSiteByIdQuery'
import { useAuthStore } from '@/stores'

export function getCheckIfSiteIsFavoriteQueryKey(siteId: MaybeRefOrGetter<number>) {
  return [...getCurrentUserQueryKey(), ...getSiteByIdQueryKey(siteId), 'isFavorite']
}

export function useCheckIfSiteIsFavoriteQuery(siteId: MaybeRefOrGetter<number>) {
  const authStore = useAuthStore()
  return useQuery({
    queryKey: getCheckIfSiteIsFavoriteQueryKey(siteId),
    queryFn: async () => {
      return (await sitesApi.checkIfSiteIsFavorite({ siteId: toValue(siteId) })).data.is_favorite
    },
    enabled: () => authStore.isAuthenticated,
  })
}
