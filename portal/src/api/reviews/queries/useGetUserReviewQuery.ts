import { reviewsApi } from '@/api'
import { getCurrentUserQueryKey } from '@/api/auth'
import { getSiteByIdQueryKey } from '@/api/sites'
import { useAuthStore } from '@/stores'
import { useQuery } from '@tanstack/vue-query'
import { toValue, type MaybeRefOrGetter } from 'vue'

export function getUserReviewQueryKey(siteId: MaybeRefOrGetter<number>) {
  return [...getCurrentUserQueryKey(), ...getSiteByIdQueryKey(siteId), 'myReview']
}

export function useGetUserReviewQuery(siteId: MaybeRefOrGetter<number>) {
  const authStore = useAuthStore()

  return useQuery({
    queryKey: getUserReviewQueryKey(siteId),
    queryFn: async () => {
      const resp = await reviewsApi.getCurrentUserReviewForSite({ siteId: toValue(siteId) })
      return resp.data
    },
    enabled: () => authStore.isAuthenticated,
  })
}
