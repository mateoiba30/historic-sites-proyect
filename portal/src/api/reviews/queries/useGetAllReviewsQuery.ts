import { reviewsApi } from '@/api'
import type { ApiReviewsApiGetAllReviewsRequest } from '@/api/_generated'
import { getSiteByIdQueryKey } from '@/api/sites/queries/useGetSiteByIdQuery'
import { useQuery } from '@tanstack/vue-query'
import type { MaybeRefOrGetter } from 'vue'
import { toValue } from 'vue'

export function getAllReviewsByIdQueryKey(
  siteId: number,
  params: ApiReviewsApiGetAllReviewsRequest,
) {
  return [...getSiteByIdQueryKey(siteId), params] as const
}

export function useGetAllReviewsQuery(
  siteId: MaybeRefOrGetter<number>,
  params: MaybeRefOrGetter<ApiReviewsApiGetAllReviewsRequest>
) {
  return useQuery({
    queryKey: getAllReviewsByIdQueryKey(toValue(siteId), toValue(params)),
    queryFn: () => {
      return reviewsApi.getAllReviews(toValue(params))
    },
    select: (response) => response.data,
  })
}
