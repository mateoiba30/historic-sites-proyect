import { useMutation, useQueryClient } from '@tanstack/vue-query'
import { toast } from 'vue-sonner'

import { authApi } from '@/api'
import {
  getCurrentUserQueryKey,
  getUserQueryKey,
} from '../queries/useGetCurrentUserQuery'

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

      toast.success('Sesión cerrada con éxito')
    },

    onError(error) {
      toast.error('Ocurrió un error al cerrar sesión', {
        description: error.message,
      })
    },
  })
}
