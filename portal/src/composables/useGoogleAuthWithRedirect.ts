import { useRoute } from 'vue-router'

import { GOOGLE_LOGIN_URL } from '@/api/auth'

export function loginWithRedirectTo(path: string) {
  const encodedPath = encodeURIComponent(path)
  const authUrl = `${GOOGLE_LOGIN_URL}?next=${encodedPath}`
  window.location.href = authUrl
}

export function useGoogleAuthWithRedirect() {
  const route = useRoute()

  function loginWithRedirectToCurrentPath() {
    loginWithRedirectTo(route.fullPath)
  }

  return {
    loginWithRedirectToCurrentPath,
  }
}
