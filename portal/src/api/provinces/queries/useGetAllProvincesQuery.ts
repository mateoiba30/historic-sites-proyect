import { provincesApi } from '@/api'
import type { ApiProvincesApiGetAllProvincesRequest } from '@/api/_generated'
import { useQuery } from '@tanstack/vue-query'

export function getAllProvincesQueryKey(params: ApiProvincesApiGetAllProvincesRequest) {
  return ['provinces', params] as const
}

export function useGetAllProveincesQuery(
  params: ApiProvincesApiGetAllProvincesRequest = { page: 1, perPage: 24 },
) {
  return useQuery({
    queryKey: getAllProvincesQueryKey(params),
    queryFn: () => {
      return provincesApi.getAllProvinces(params)
    },
    select: (response) => response.data,
    staleTime: Infinity,
  })
}
