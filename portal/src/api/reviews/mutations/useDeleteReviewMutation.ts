import { reviewsApi } from '@/api'
import type { ApiReviewsApiDeleteReviewRequest } from '@/api/_generated'
import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { getMyReviewsQueryKey } from '../queries/useGetMyReviewsQuery'
import { toast } from 'vue-sonner'

export function useDeleteReviewMutation() {
  const queryClient = useQueryClient()

  return useMutation({
    async mutationFn(deleteReviewRequest: ApiReviewsApiDeleteReviewRequest) {
      await reviewsApi.deleteReview(deleteReviewRequest)
    },

    onSuccess(_, deleteReviewRequest) {
      // Invalidar la query de mis reseñas para refrescar la lista
      queryClient.invalidateQueries({ queryKey: getMyReviewsQueryKey() })
      toast.success('Reseña eliminada con éxito')
    },

    onError(error) {
      toast.error('Ocurrió un error al eliminar la reseña', {
        description: error.message,
      })
    },
  })
}
