<script setup lang="ts">
import SiteCard from '@/components/SiteCard.vue'
import type { UseQueryReturnType } from '@tanstack/vue-query'
import type { SitesListResponse } from '@/api/_generated'

const props = defineProps<{
  sites: UseQueryReturnType<SitesListResponse, Error>
  page: number
  totalPages: number
  onNextPage: () => void
  onPrevPage: () => void
}>()

// DESDE EL HOOK: data, isLoading, isError
const { data, isLoading, isError } = props.sites
</script>

<template>
  <div class="w-full">

    <!-- Loading -->
    <div v-if="isLoading" class="text-center py-8 text-gray-500">
      Cargando sitios...
    </div>

    <!-- Error -->
    <div v-else-if="isError" class="text-center py-8 text-red-600 bg-red-50 rounded">
      Error al cargar sitios
    </div>

    <!-- GRID -->
    <div v-else-if="data?.data && data.data.length > 0" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
      <SiteCard v-for="site in data.data" :key="site.id" :site="site" />
    </div>

    <!-- NO RESULTS -->
    <div v-else class="text-center py-10 text-gray-500">
      No se encontraron sitios históricos.
    </div>

    <!-- PAGINACIÓN -->
    <div v-if="props.totalPages > 1" class="flex justify-center items-center gap-4 mt-8">
      <button class="px-4 py-2 bg-gray-200 rounded disabled:opacity-50"
              @click="props.onPrevPage"
              :disabled="props.page === 1">
        ◀ Anterior
      </button>

      <span class="text-gray-700">Página {{ props.page }} de {{ props.totalPages }}</span>

      <button class="px-4 py-2 bg-gray-200 rounded disabled:opacity-50"
              @click="props.onNextPage"
              :disabled="props.page === props.totalPages">
        Siguiente ▶
      </button>
    </div>

  </div>
</template>
