import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { toast } from 'vue-sonner'

import { sitesApi } from '@/api'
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

    onError(error) {
      toast.error('Ocurrió un error al eliminar de favoritos', {
        description: error.message,
      })
    },
  })
}
