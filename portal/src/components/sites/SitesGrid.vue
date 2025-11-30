<script setup lang="ts">
import type { SitesListResponse } from '@/api/_generated'
import type { UseQueryReturnType } from '@tanstack/vue-query'

import Pagination from '@/components/Pagination.vue'
import SiteCard from '@/components/SiteCard.vue'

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
    <div
      v-else-if="isError"
      class="text-center py-8 text-red-600 bg-red-50 rounded"
    >
      Error al cargar sitios
    </div>

    <!-- GRID -->
    <div
      v-else-if="data?.data && data.data.length > 0"
      class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6"
    >
      <SiteCard
        v-for="site in data.data"
        :key="site.id"
        :site="site"
        variant="detailed"
      />
    </div>

    <!-- NO RESULTS -->
    <div v-else class="text-center py-10 text-gray-500">
      No se encontraron sitios históricos.
    </div>

    <!-- PAGINACIÓN -->
    <div v-if="data?.meta" class="mt-8 mb-12">
      <Pagination
        :pagination="data.meta"
        @prev="props.onPrevPage"
        @next="props.onNextPage"
      />
    </div>
  </div>
</template>
