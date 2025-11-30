import type { ApiReviewsApiGetAllReviewsRequest } from '@/api/_generated'
import type { MaybeRefOrGetter } from 'vue'

import { toValue } from 'vue'

import { useQuery } from '@tanstack/vue-query'

import { reviewsApi } from '@/api'
import { getSiteByIdQueryKey } from '@/api/sites/queries/useGetSiteByIdQuery'

export function getAllReviewsByIdQueryKey(
  siteId: MaybeRefOrGetter<number>,
  params: MaybeRefOrGetter<ApiReviewsApiGetAllReviewsRequest>,
) {
  return [...getSiteByIdQueryKey(siteId), params] as const
}

export function useGetAllReviewsQuery(
  siteId: MaybeRefOrGetter<number>,
  params: MaybeRefOrGetter<ApiReviewsApiGetAllReviewsRequest>,
) {
  return useQuery({
    queryKey: getAllReviewsByIdQueryKey(siteId, params),
    queryFn: () => {
      return reviewsApi.getAllReviews(toValue(params))
    },
    select: (response) => response.data,
  })
}
