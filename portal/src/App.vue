<script setup lang="ts">
import './styles.css'

import { onMounted } from 'vue'

import { Toaster } from '@/components/ui/sonner'

import MaintenancePage from '@/components/MaintenancePage.vue'
import { useFingerprint } from '@/composables/useFingerprint'
import { useMaintenanceMode } from '@/composables/useMaintenanceMode'
import MainLayout from '@/layouts/MainLayout.vue'

import 'vue-sonner/style.css'

import { useColorMode } from '@vueuse/core'

const { loadFingerprint } = useFingerprint()
const { isMaintenanceMode, maintenanceMessage, isLoading } =
  useMaintenanceMode()
const mode = useColorMode()

onMounted(async () => {
  // Pre-cargar el fingerprint al iniciar la app
  try {
    await loadFingerprint()
  } catch (error) {
    console.error('Error al pre-cargar fingerprint:', error)
  }
})
</script>

<template>
  <!-- Mostrar página de mantenimiento si el flag está activo -->
  <MaintenancePage
    v-if="!isLoading && isMaintenanceMode"
    :message="maintenanceMessage"
  />
  <!-- Mostrar la app normal si no está en mantenimiento -->
  <MainLayout v-else>
    <RouterView />
    <Toaster
      position="top-center"
      rich-colors
      :theme="mode === 'dark' ? 'dark' : 'light'"
    />
  </MainLayout>
</template>
