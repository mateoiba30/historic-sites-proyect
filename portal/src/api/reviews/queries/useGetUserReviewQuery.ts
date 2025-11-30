import { reviewsApi } from '@/api'
import { getCurrentUserQueryKey } from '@/api/auth'
import { getSiteByIdQueryKey } from '@/api/sites'
import { useAuthStore } from '@/stores'
import { useQuery } from '@tanstack/vue-query'
import { isAxiosError } from 'axios'
import { toValue, type MaybeRefOrGetter } from 'vue'

export function getUserReviewQueryKey(siteId: MaybeRefOrGetter<number>) {
  return [...getCurrentUserQueryKey(), ...getSiteByIdQueryKey(siteId), 'myReview']
}

export function useGetUserReviewQuery(siteId: MaybeRefOrGetter<number>) {
  const authStore = useAuthStore()

  return useQuery({
    queryKey: getUserReviewQueryKey(siteId),
    queryFn: async () => {
      try {
        const resp = await reviewsApi.getCurrentUserReviewForSite({ siteId: toValue(siteId) })
        return resp.data
      } catch (error: unknown) {
        if (isAxiosError(error) && error.response?.status === 404) return null
        throw error
      }
    },
    enabled: () => authStore.isAuthenticated,
  })
}
