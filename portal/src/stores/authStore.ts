import { computed, watch } from 'vue'
import { defineStore } from 'pinia'
import { useGetUserQuery, useLogoutMutation } from '@/api/auth'
import { useRouter } from 'vue-router'

export const useAuthStore = defineStore('auth', () => {
  const router = useRouter()

  const { data: currentUser, isLoading } = useGetUserQuery()
  const logoutMutation = useLogoutMutation()

  const isAuthenticated = computed(() => !!currentUser.value)
  const isFetchingUser = computed(() => isLoading.value)

  async function logout() {
    await logoutMutation.mutateAsync()
  }

  // 4. Observadores para manejo de rutas/seguridad (Opcional)
  watch(isAuthenticated, (isAuth) => {
    if (!isAuth && router.currentRoute.value.meta.requiresAuth) {
        void router.push({ name: 'home' })
    }
  })

  return {
    currentUser,
    isAuthenticated,
    isFetchingUser,
    logout,
  }
})
