import { sitesApi } from '@/api'
import type { ApiSitesApiGetFavoriteSitesRequest } from '@/api/_generated'
import { useGetCurrentUserQuery } from '@/api/auth'
import { useQuery } from '@tanstack/vue-query'

export function getFavoriteSitesQueryKey(params: ApiSitesApiGetFavoriteSitesRequest) {
  return ['sites', 'favorites', params] as const
}

export function useGetFavoriteSitesQuery(params: ApiSitesApiGetFavoriteSitesRequest) {
  const { data: currentUser } = useGetCurrentUserQuery()

  return useQuery({
    queryKey: getFavoriteSitesQueryKey(params),
    queryFn: () => {
      return sitesApi.getFavoriteSites(params)
    },
    select: (response) => response.data,
    enabled: !!currentUser.value?.id,
  })
}
