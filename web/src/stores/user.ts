import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useUserStore = defineStore('user', () => {
  // Estado que maneja la autenticación
  const isAuthenticated = ref(true) // Establecido a TRUE temporalmente para ver la sección "Favoritos"

  // Getters
  const isGuest = computed(() => !isAuthenticated.value)

  // Acciones (para simular el login/logout)
  function login() {
    isAuthenticated.value = true
    console.log('Usuario ha iniciado sesión.')
  }

  function logout() {
    isAuthenticated.value = false
    console.log('Usuario ha cerrado sesión.')
  }

  return { isAuthenticated, isGuest, login, logout }
})