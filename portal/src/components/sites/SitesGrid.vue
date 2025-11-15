<script setup lang="ts">
import { ref, computed } from 'vue'
import SiteCard from '@/components/SiteCard.vue'

interface Site {
  id: number
  name: string
  coverImageUrl: string
  city: string
  province: string
  tags: string
  rating?: number | null 
}

// Props
const props = defineProps<{
  sites: Site[]
}>()

// Estado de paginación
const currentPage = ref(1)
const pageSize = 8 // cantidad de sitios por página

// Cálculos
const totalPages = computed(() => Math.ceil(props.sites.length / pageSize))
const paginatedSites = computed(() => {
  const start = (currentPage.value - 1) * pageSize
  const end = start + pageSize
  return props.sites.slice(start, end)
})

// Navegación entre páginas
function nextPage() {
  if (currentPage.value < totalPages.value) currentPage.value++
}
function prevPage() {
  if (currentPage.value > 1) currentPage.value--
}
</script>

<template>
  <div class="sites-grid">
    <!-- GRID -->
    <div
      v-if="paginatedSites && paginatedSites.length"
      class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6"
    >
      <SiteCard
        v-for="site in paginatedSites"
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
        @click="prevPage"
        :disabled="currentPage === 1"
      >
        ◀ Anterior
      </button>

      <span class="text-gray-700">
        Página {{ currentPage }} de {{ totalPages }}
      </span>

      <button
        class="px-4 py-2 bg-gray-200 rounded disabled:opacity-50"
        @click="nextPage"
        :disabled="currentPage === totalPages"
      >
        Siguiente ▶
      </button>
    </div>
  </div>
</template>

