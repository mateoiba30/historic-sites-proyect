import { reviewsApi } from '@/api'
import { getSiteByIdQueryKey } from '@/api/sites'
import { useQuery } from '@tanstack/vue-query'
import { toValue, type MaybeRefOrGetter } from 'vue'

export function getUserReviewQueryKey(siteId: MaybeRefOrGetter<number>) {
  return [...getSiteByIdQueryKey(siteId), 'my-review']
}

export function useGetUserReviewQuery(siteId: MaybeRefOrGetter<number>) {
  return useQuery({
    queryKey: getUserReviewQueryKey(siteId),
    queryFn: () => {
      return reviewsApi.getCurrentUserReviewForSite({ siteId: toValue(siteId) })
    },
    select: (response) => response.data,
  })
}
