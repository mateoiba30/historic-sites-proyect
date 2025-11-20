import type { MaybeRefOrGetter } from 'vue'
import type { ApiSitesApiGetFavoriteSitesRequest } from '@/api/_generated'

import { computed, toValue } from 'vue'
import { useQuery } from '@tanstack/vue-query'
import { sitesApi } from '@/api'
import { getCurrentUserQueryKey, useGetCurrentUserQuery } from '@/api/auth'

export function getFavoriteSitesQueryKey(params: MaybeRefOrGetter<ApiSitesApiGetFavoriteSitesRequest>) {
  return [...getCurrentUserQueryKey(), 'sites', 'favorites', params] as const
}

export function useGetFavoriteSitesQuery(
  params: MaybeRefOrGetter<ApiSitesApiGetFavoriteSitesRequest>,
) {
  const { data: currentUser } = useGetCurrentUserQuery()

  return useQuery({
    queryKey: getFavoriteSitesQueryKey(params),
    queryFn: () => {
      return sitesApi.getFavoriteSites(toValue(params))
    },
    select: (response) => response.data,
    enabled: computed(() => !!currentUser.value?.id),
  })
}
