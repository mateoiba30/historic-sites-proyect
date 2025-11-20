import { sitesApi } from '@/api'
import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { getCheckIfSiteIsFavoriteQueryKey } from '../queries'

export function useRemoveSiteFromFavoritesMutation() {
  const queryClient = useQueryClient()

  return useMutation({
    async mutationFn(siteId: number) {
      await sitesApi.removeSiteFromFavorites({ siteId })
    },

    onSuccess(_, siteId) {
      queryClient.setQueryData(getCheckIfSiteIsFavoriteQueryKey(siteId), false)
    },
  })
}
