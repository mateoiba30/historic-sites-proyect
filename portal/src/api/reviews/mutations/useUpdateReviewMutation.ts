import type { ApiReviewsApiUpdateReviewRequest } from '@/api/_generated'

import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { toast } from 'vue-sonner'

import { reviewsApi } from '@/api'
import { getMyReviewsQueryKey } from '../queries/useGetMyReviewsQuery'
import { getUserReviewQueryKey } from '../queries/useGetUserReviewQuery'

export function useUpdateReviewMutation() {
  const queryClient = useQueryClient()

  return useMutation({
    async mutationFn(updateReviewRequest: ApiReviewsApiUpdateReviewRequest) {
      const resp = await reviewsApi.updateReview(updateReviewRequest)
      return resp.data
    },

    onSuccess(updatedReview, updateReviewRequest) {
      // Invalidar la query de mis reseñas para refrescar la lista
      queryClient.invalidateQueries({ queryKey: getMyReviewsQueryKey() })
      // Actualizar también la query de la reseña del usuario para este sitio
      queryClient.setQueryData(
        getUserReviewQueryKey(updateReviewRequest.siteId),
        updatedReview,
      )
      toast.success('Reseña actualizada con éxito')
    },

    onError(error) {
      toast.error('Ocurrió un error al actualizar la reseña', {
        description: error.message,
      })
    },
  })
}
