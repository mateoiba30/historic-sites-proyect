import type { ApiReviewsApiDeleteReviewRequest } from '@/api/_generated'

import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { toast } from 'vue-sonner'

import { reviewsApi } from '@/api'
import { getMyReviewsQueryKey } from '../queries'
import { getUserReviewQueryKey } from '../queries/useGetUserReviewQuery'

export function useDeleteReviewMutation() {
  const queryClient = useQueryClient()

  return useMutation({
    async mutationFn(deleteReviewRequest: ApiReviewsApiDeleteReviewRequest) {
      await reviewsApi.deleteReview(deleteReviewRequest)
    },

    onSuccess(_resp, deleteReviewRequest) {
      // Invalidar la query de mis reseñas para refrescar la lista
      queryClient.invalidateQueries({ queryKey: getMyReviewsQueryKey() })

      // Actualizar también la query de la reseña del usuario para este sitio
      queryClient.setQueryData(
        getUserReviewQueryKey(deleteReviewRequest.siteId),
        null,
      )

      toast.success('Reseña eliminada con éxito')
    },

    onError(error) {
      toast.error('Ocurrió un error al eliminar la reseña', {
        description: error.message,
      })
    },
  })
}
