import type { AxiosError } from 'axios'

import { useQuery } from '@tanstack/vue-query'

import { authApi } from '@/api'

// `getCurrentUserQueryKey` se usa para invalidar y eliminar la caché de todas
// las queries que dependen del usuario actual. El problema es que al hacer eso
// se borra tambien la caché que mantiene la referencia al usuario actual,
// rompiendo con el manejo del estado del usuario.
//
// Por eso, la solución es tener una queryKey independiente para el estado del
// usuario (`getUserQueryKey`) y otra para las queries que dependen del usuario
// actual (`getCurrentUserQueryKey`).

export function getUserQueryKey() {
  return ['user'] as const
}

export function getCurrentUserQueryKey() {
  return ['user', 'current'] as const
}

export function useGetUserQuery() {
  return useQuery({
    queryKey: getUserQueryKey(),
    queryFn: async () => {
      try {
        return (await authApi.getCurrentUser()).data
      } catch (err) {
        const status = (err as AxiosError).response?.status
        if (!status || [401, 403, 422].includes(status)) return null
        throw err
      }
    },
    staleTime: 1000 * 60 * 5, // 5 minutos
  })
}
