import { sitesApi } from '@/api'
import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { getCheckIfSiteIsFavoriteQueryKey } from '../queries'

export function useAddSiteToFavoritesMutation() {
  const queryClient = useQueryClient()

  return useMutation({
    async mutationFn(siteId: number) {
      await sitesApi.addSiteToFavorites({ siteId })
    },

    onSuccess(_, siteId) {
      queryClient.setQueryData(getCheckIfSiteIsFavoriteQueryKey(siteId), true)
    },
  })
}
