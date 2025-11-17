<script setup lang="ts">
import './styles.css'
import MainLayout from '@/layouts/MainLayout.vue'
import { useFingerprint } from '@/composables/useFingerprint'
import { onMounted } from 'vue'

const { loadFingerprint } = useFingerprint()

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
  <MainLayout>
    <RouterView />
  </MainLayout>
</template>
