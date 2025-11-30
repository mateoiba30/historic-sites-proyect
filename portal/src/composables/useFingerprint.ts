import { ref } from 'vue'

import FingerprintJS from '@fingerprintjs/fingerprintjs'

const fingerprint = ref<string | null>(null)
const isLoading = ref(false)
const error = ref<Error | null>(null)

export function useFingerprint() {
  async function loadFingerprint(): Promise<string> {
    // Si ya tenemos el fingerprint lo retornamos
    if (fingerprint.value) return fingerprint.value

    try {
      isLoading.value = true
      error.value = null

      const fp = await FingerprintJS.load()
      const result = await fp.get()
      fingerprint.value = result.visitorId

      return result.visitorId
    } catch (err) {
      error.value =
        err instanceof Error ? err : new Error('Error al obtener fingerprint')
      throw error.value
    } finally {
      isLoading.value = false
    }
  }

  return {
    loadFingerprint,
    fingerprint,
    isLoading,
    error,
  }
}
