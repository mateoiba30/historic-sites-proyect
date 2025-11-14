<script setup lang="ts">
import { onMounted, ref } from 'vue';

const siteId = ref<string>('Cargando ID...');

onMounted(() => {
  siteId.value = 'ID temporal de la ruta';
});
</script>

<template>
  <div class="p-6 bg-gray-50 min-h-screen">
    <h1 class="text-3xl font-bold text-blue-600 mb-4">
      Vista de Detalle del Sitio Histórico
    </h1>
    <p class="text-gray-700">
      Este es el componente de la página para el sitio con ID: <span class="font-mono bg-yellow-100 px-2 py-0.5 rounded">{{ siteId }}</span>
    </p>
    <div class="mt-8 border-t pt-4">
    </div>
  </div>
</template>

<style scoped>
</style>