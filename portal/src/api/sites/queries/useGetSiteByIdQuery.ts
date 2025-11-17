import { sitesApi } from '@/api'
import { useFingerprint } from '@/composables/useFingerprint'
import { useQuery } from '@tanstack/vue-query'
import { computed } from 'vue'

export function getSiteByIdQueryKey(siteId: number) {
  return ['sites', siteId] as const
}

export function useGetSiteById(siteId: number) {
  const { isLoading: fpIsLoading, fingerprint } = useFingerprint()

  return useQuery({
    queryKey: getSiteByIdQueryKey(siteId),
    queryFn: () => {
      return sitesApi.getSiteById({
        siteId,
        // Es seguro por el enabled
        fingerprint: fingerprint.value!,
      })
    },
    select: (response) => response.data,
    enabled: computed(() => !fpIsLoading.value && !!fingerprint.value),
  })
}
