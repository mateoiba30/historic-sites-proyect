import type { MaybeRefOrGetter } from 'vue'

import { computed, toValue } from 'vue'

import { useQuery } from '@tanstack/vue-query'

import { sitesApi } from '@/api'
import { useFingerprint } from '@/composables/useFingerprint'

export function getSiteByIdQueryKey(siteId: MaybeRefOrGetter<number>) {
  return ['sites', siteId] as const
}

export function useGetSiteById(siteId: MaybeRefOrGetter<number>) {
  const { isLoading: fpIsLoading, fingerprint } = useFingerprint()

  return useQuery({
    queryKey: [...getSiteByIdQueryKey(siteId), fingerprint],
    queryFn: () => {
      return sitesApi.getSiteById({
        siteId: toValue(siteId),
        fingerprint: toValue(fingerprint)!, // Es seguro por el enabled
      })
    },
    select: (response) => response.data,
    enabled: computed(() => !fpIsLoading.value && !!fingerprint.value),
  })
}
