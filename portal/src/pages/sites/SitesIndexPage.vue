<template>
  <div class="w-full">

    <!-- FILTROS + GRID -->
    <div class="flex justify-center w-full">
      <div class="flex flex-col items-center space-y-4 w-full max-w-6xl mt-4 px-4">

        <!-- FILTROS: usamos tu componente tal cual -->
        <SitesFilters />

        <!-- RESULTADOS / GRID -->
        <div class="w-full">
          <!-- Loading -->
          <div v-if="isLoading" class="text-center py-8 text-gray-500">Cargando sitios...</div>

          <!-- Error -->
          <div v-else-if="error" class="text-center py-8 text-red-600 bg-red-50 rounded">
            Error al cargar sitios: {{ (error as any)?.message ?? 'Error' }}
          </div>

          <!-- NO RESULTS -->
          <div v-else-if="sitesList.length === 0" class="text-center py-10 text-gray-500">
            No se encontraron sitios con los filtros aplicados
          </div>

          <!-- LISTA -->
          <div v-else class="sites-grid grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 mt-4 w-full">
            <SiteCard
              v-for="site in sitesList"
              :key="site.id"
              :site="site"
            />
          </div>

          <!-- PAGINACIÓN -->
          <div v-if="sitesList.length > 0" class="flex justify-center items-center gap-4 mt-8">
            <button
              @click="goToPage(currentPage - 1)"
              :disabled="currentPage <= 1"
              class="px-4 py-2 rounded bg-blue-600 text-white disabled:opacity-50"
            >
              ◀ Anterior
            </button>

            <span class="text-gray-700 font-medium">Página {{ currentPage }} de {{ totalPages }}</span>

            <button
              @click="goToPage(currentPage + 1)"
              :disabled="currentPage >= totalPages"
              class="px-4 py-2 rounded bg-blue-600 text-white disabled:opacity-50"
            >
              Siguiente ▶
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import { useSitesFilters } from '@/composables/useSitesFilters'
import { useGetAllSitesQuery } from '@/api/sites/queries'
import SitesFilters from '@/components/sites/SitesFilters.vue'
import SiteCard from '@/components/SiteCard.vue'

// Composable de filtros
const filters = useSitesFilters()

// Paginación
const currentPage = ref(1)
const perPage = 24

// Query params con paginación — usar apiParams del composable
const queryParamsWithPagination = computed(() => ({
  ...(filters.apiParams?.value ?? {}),
  page: currentPage.value,
  perPage
}))

// Query de sitios — pasar el computed.value (tu hook acepta objeto plano)
const {
  data: sites, // respuesta cruda de la API (puede ser { data, meta } u otra forma)
  isLoading,
  error,
  refetch
} = useGetAllSitesQuery(queryParamsWithPagination.value)

// Extraer la lista real de sitios (robusto a distintas formas de respuesta)
const sitesList = computed(() => {
  const r = (sites as any)
  if (!r) return []
  // caso común: { data: [...] }
  if (r.data && Array.isArray(r.data)) return r.data
  // caso: { items: [...] }
  if (r.items && Array.isArray(r.items)) return r.items
  // caso: devuelve array directamente
  if (Array.isArray(r)) return r
  return []
})

// Total items y perPage con fallbacks (puede venir en meta o en root)
const totalItems = computed(() => {
  const r = (sites as any)
  if (!r) return 0
  if (r.meta && (r.meta.total !== undefined)) return Number(r.meta.total)
  if (r.total !== undefined) return Number(r.total)
  // fallback a length del array devuelto
  return sitesList.value.length
})

const perPageValue = computed(() => {
  const r = (sites as any)
  if (!r) return perPage
  if (r.meta && (r.meta.perPage !== undefined)) return Number(r.meta.perPage)
  if (r.perPage !== undefined) return Number(r.perPage)
  return perPage
})

const totalPages = computed(() => {
  const tp = perPageValue.value || perPage
  return tp > 0 ? Math.max(1, Math.ceil(totalItems.value / tp)) : 1
})

// Navegar a una página
function goToPage(page: number) {
  const p = Math.max(1, Math.min(page, totalPages.value))
  if (p === currentPage.value) return
  currentPage.value = p
  // refetch explícito si tu hook no reejecuta automáticamente
  try { refetch?.() } catch {}
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Resetear página cuando cambien los filtros aplicados
watch(
  () => filters.appliedFilters.value,
  () => {
    currentPage.value = 1
  },
  { deep: true }
)

// Computed para estado de favoritos (visual)
const isFavoritesActive = computed(() => {
  return !!(filters.apiParams?.value as any)?.favorites
})

// Toggle simple para Favoritos (activa/desactiva el filtro y aplica)
function toggleFavoritesFilter() {
  const fav = !!(filters.formValues.value as any).favorites
  filters.updateField('favorites', !fav)
  filters.applyFilters()
}

// Acción crear (simple placeholder)
function handleCreate() {
  alert('Crear sitio (pendiente)')
}
</script>

<style scoped>
.sites-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
}

.loading,
.error,
.no-results {
  padding: 3rem;
  text-align: center;
  color: #6b7280;
}
</style>






