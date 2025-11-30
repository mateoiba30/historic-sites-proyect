import { computed } from 'vue'

import { useQuery } from '@tanstack/vue-query'

interface MaintenanceFlagResponse {
  name: string
  is_active: boolean
  maintenance_message: string | null
  updated_at: string | null
}

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ??
  'https://admin-grupo27.proyecto2025.linti.unlp.edu.ar'

export function useMaintenanceMode() {
  const queryKey = ['maintenance-mode'] as const

  const { data, isLoading, error, refetch } = useQuery<MaintenanceFlagResponse>(
    {
      queryKey,
      queryFn: async () => {
        const response = await fetch(
          `${API_BASE_URL}/api/feature-flags/portal-maintenance`,
          {
            credentials: 'include',
            headers: {
              'Content-Type': 'application/json',
            },
          },
        )

        if (!response.ok) {
          throw new Error(
            `Failed to fetch maintenance status: ${response.statusText}`,
          )
        }

        return response.json() as Promise<MaintenanceFlagResponse>
      },
      // Refrescar cada 30 segundos para detectar cambios en tiempo real
      refetchInterval: 30000,
      // Mantener los datos en caché mientras la app está activa
      staleTime: 0,
    },
  )

  const isMaintenanceMode = computed(() => {
    return data.value?.is_active ?? false
  })

  const maintenanceMessage = computed(() => {
    return (
      data.value?.maintenance_message ??
      'El portal está en mantenimiento. Por favor, intente nuevamente más tarde.'
    )
  })

  return {
    isMaintenanceMode,
    maintenanceMessage,
    isLoading,
    error,
    refetch,
  }
}
