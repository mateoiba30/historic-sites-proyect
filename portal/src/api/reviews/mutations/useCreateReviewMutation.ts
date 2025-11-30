import type { ApiReviewsApiCreateReviewRequest } from '@/api/_generated'

import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { toast } from 'vue-sonner'

import { reviewsApi } from '@/api'
import { getUserReviewQueryKey } from '../queries/useGetUserReviewQuery'

export function useCreateReviewMutation() {
  const queryClient = useQueryClient()

  return useMutation({
    async mutationFn(createReviewRequest: ApiReviewsApiCreateReviewRequest) {
      const resp = await reviewsApi.createReview(createReviewRequest)
      return resp.data
    },

    onSuccess(newReview, createReviewRequest) {
      queryClient.setQueryData(
        getUserReviewQueryKey(createReviewRequest.siteId),
        newReview,
      )
      toast.success('Reseña creada con éxito')
    },

    onError(error) {
      toast.error('Ocurrió un error al crear la reseña', {
        description: error.message,
      })
    },
  })
}
