import { sitesApi } from '@/api'
import { getCurrentUserQueryKey, useGetCurrentUserQuery } from '@/api/auth'
import { useQuery } from '@tanstack/vue-query'
import { toValue, type MaybeRefOrGetter } from 'vue'

export function getCheckIfSiteIsFavoriteQueryKey(siteId: MaybeRefOrGetter<number>) {
  return [...getCurrentUserQueryKey(), 'sites', siteId, 'isFavorite']
}

export function useCheckIfSiteIsFavoriteQuery(siteId: MaybeRefOrGetter<number>) {
  const { data: currentUser } = useGetCurrentUserQuery()

  return useQuery({
    queryKey: getCheckIfSiteIsFavoriteQueryKey(siteId),
    queryFn: async () => {
      return (await (sitesApi.checkIfSiteIsFavorite({ siteId: toValue(siteId) }))).data.is_favorite
    },
    enabled: () => !!currentUser.value?.id,
  })
}
