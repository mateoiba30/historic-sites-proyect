import type { AxiosError } from "axios"
import { authApi } from "@/api"
import { useQuery } from "@tanstack/vue-query"

export function getCurrentUserQueryKey(): string[] {
  return ['currentUser']
}

export function useGetCurrentUserQuery() {
  return useQuery({
    queryKey: getCurrentUserQueryKey(),
    queryFn: async () => {
      try {
        return (await authApi.getCurrentUser()).data
      } catch (err) {
        const status = (err as AxiosError).response?.status
        if (!status || [401, 403, 422].includes(status)) return null
        throw err
      }
    },
    staleTime: Infinity,
  })
}
