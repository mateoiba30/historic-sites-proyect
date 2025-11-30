import { tagsApi } from '@/api'
import type { ApiTagsApiGetAllTagsRequest } from '@/api/_generated'
import { useQuery } from '@tanstack/vue-query'

export function getAllTagsQueryKey(params: ApiTagsApiGetAllTagsRequest) {
  return ['tags', params] as const
}

export function useGetAllTagsQuery(params: ApiTagsApiGetAllTagsRequest) {
  return useQuery({
    queryKey: getAllTagsQueryKey(params),
    queryFn: () => {
      return tagsApi.getAllTags(params)
    },
    select: (response) => response.data,
    staleTime: Infinity,
  })
}
