<script setup lang="ts">
import { ref } from 'vue'
import SiteCard from '@/components/SiteCard.vue'

interface Site {
  id: number
  name: string
  short_description: string
  description: string
  city: string
  province: string
  country: string
  lat: number
  long: number
  tags: string[]
  state_of_conservation: string
  inserted_at: string
  updated_at: string
}

const props = defineProps<{
  sites: Site[]
  page: number
  totalPages: number
  onNextPage: () => void
  onPrevPage: () => void
}>()
</script>

<template>
  <div class="sites-grid">
    <!-- GRID -->
    <div
      v-if="sites && sites.length"
      class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6"
    >
      <SiteCard
        v-for="site in sites"
        :key="site.id"
        :site="site"
      />
    </div>

    <div v-else class="text-center py-10 text-muted-foreground">
      No se encontraron sitios históricos.
    </div>

    <!-- PAGINACIÓN -->
    <div
      v-if="totalPages > 1"
      class="flex justify-center items-center gap-4 mt-8"
    >
      <button
        class="px-4 py-2 bg-gray-200 rounded disabled:opacity-50"
        @click="props.onPrevPage"
        :disabled="props.page === 1"
      >
        ◀ Anterior
      </button>

      <span class="text-gray-700">
        Página {{ props.page }} de {{ props.totalPages }}
      </span>

      <button
        class="px-4 py-2 bg-gray-200 rounded disabled:opacity-50"
        @click="props.onNextPage"
        :disabled="props.page === totalPages"
      >
        Siguiente ▶
      </button>
    </div>
  </div>
</template>


