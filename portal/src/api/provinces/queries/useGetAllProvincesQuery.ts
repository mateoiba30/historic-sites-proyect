import type { ApiProvincesApiGetAllProvincesRequest } from '@/api/_generated'
import type { MaybeRefOrGetter } from 'vue'

import { toValue } from 'vue'

import { useQuery } from '@tanstack/vue-query'

import { provincesApi } from '@/api'

export function getAllProvincesQueryKey(
  params: MaybeRefOrGetter<ApiProvincesApiGetAllProvincesRequest>,
) {
  return ['provinces', params] as const
}

export function useGetAllProvincesQuery(
  params: MaybeRefOrGetter<ApiProvincesApiGetAllProvincesRequest> = {
    page: 1,
    perPage: 24,
  },
) {
  return useQuery({
    queryKey: getAllProvincesQueryKey(params),
    queryFn: () => {
      return provincesApi.getAllProvinces(toValue(params))
    },
    select: (response) => response.data,
    staleTime: Infinity,
  })
}
