import type { ApiTagsApiGetAllTagsRequest } from '@/api/_generated'
import type { MaybeRefOrGetter } from 'vue'

import { toValue } from 'vue'

import { useQuery } from '@tanstack/vue-query'

import { tagsApi } from '@/api'

export function getAllTagsQueryKey(
  params: MaybeRefOrGetter<ApiTagsApiGetAllTagsRequest>,
) {
  return ['tags', params] as const
}

export function useGetAllTagsQuery(
  params: MaybeRefOrGetter<ApiTagsApiGetAllTagsRequest>,
) {
  return useQuery({
    queryKey: getAllTagsQueryKey(params),
    queryFn: () => {
      return tagsApi.getAllTags(toValue(params))
    },
    select: (response) => response.data,
    staleTime: Infinity,
  })
}
