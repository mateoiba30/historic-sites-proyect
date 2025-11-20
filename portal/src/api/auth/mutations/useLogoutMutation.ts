import { authApi } from '@/api'
import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { getCurrentUserQueryKey, getUserQueryKey } from '../queries/useGetCurrentUserQuery'

export function useLogoutMutation() {
  const queryClient = useQueryClient()

  return useMutation({
    async mutationFn() {
      void (await authApi.logout())
    },

    onSuccess() {
      queryClient.setQueryData(getUserQueryKey(), null)

      queryClient.removeQueries({
        queryKey: getCurrentUserQueryKey(),
      })
    },
  })
}
