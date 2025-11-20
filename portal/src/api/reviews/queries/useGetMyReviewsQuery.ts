import { useQuery } from '@tanstack/vue-query'
import { reviewsApi } from '@/api'
import { getCurrentUserQueryKey, useGetCurrentUserQuery } from '@/api/auth'
import { computed } from 'vue'

export function getMyReviewsQueryKey() {
  return [...getCurrentUserQueryKey(), 'reviews'] as const
}

export function useGetMyReviewsQuery() {
  const { data: currentUser } = useGetCurrentUserQuery()
  const isAuthenticated = computed(() => !!currentUser.value)

  return useQuery({
    queryKey: getMyReviewsQueryKey(),
    queryFn: async () => {
      const response = await reviewsApi.getMyReviews()
      return response.data
    },
    enabled: isAuthenticated,
  })
}
