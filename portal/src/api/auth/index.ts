export * from './mutations'
export * from './queries'

export const GOOGLE_LOGIN_URL =
  (import.meta.env.VITE_API_BASE_URL ??
    'https://admin-grupo27.proyecto2025.linti.unlp.edu.ar') +
  '/api/auth/google/login'

// Alias para compatibilidad
export const LOGIN_URL = GOOGLE_LOGIN_URL
