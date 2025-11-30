import { useQuery } from '@tanstack/vue-query'

import { reviewsApi } from '@/api'
import { getCurrentUserQueryKey } from '@/api/auth'
import { useAuthStore } from '@/stores'

export function getMyReviewsQueryKey() {
  return [...getCurrentUserQueryKey(), 'reviews'] as const
}

export function useGetMyReviewsQuery() {
  const authStore = useAuthStore()

  return useQuery({
    queryKey: getMyReviewsQueryKey(),
    queryFn: async () => {
      const response = await reviewsApi.getMyReviews()
      return response.data
    },
    enabled: () => authStore.isAuthenticated,
  })
}
