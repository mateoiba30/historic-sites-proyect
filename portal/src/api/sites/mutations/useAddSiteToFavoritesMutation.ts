import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { toast } from 'vue-sonner'

import { sitesApi } from '@/api'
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

    onError(error) {
      toast.error('Ocurrió un error al agregar a favoritos', {
        description: error.message,
      })
    },
  })
}
