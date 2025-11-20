<template>
  <div class="w-full">
    <div class="flex justify-center w-full">
      <div class="flex flex-col items-center space-y-4 w-full max-w-6xl mt-4 px-4">
        
        <!-- FILTROS -->
        <SitesFilters />

        <!-- MAPA INTERACTIVO COLAPSABLE -->
        <div class="w-full border border-border rounded-md overflow-hidden">
          <!-- Barra colapsable -->
          <button
            @click="isMapExpanded = !isMapExpanded"
            class="w-full px-4 py-3 flex items-center justify-between bg-muted/30 hover:bg-muted/50 transition-colors"
          >
            <Text variant="p" class="font-medium">Mapa de ubicación</Text>
            <ChevronDown v-if="!isMapExpanded" class="w-5 h-5 text-muted-foreground" />
            <ChevronUp v-else class="w-5 h-5 text-muted-foreground" />
          </button>

          <!-- Contenido del mapa -->
          <div
            v-if="isMapExpanded"
            class="p-4"
          >
            <SiteMap
              :lat="selectedLat"
              :lon="selectedLon"
              name="Ubicación"
              short-description="Haz clic en el mapa para seleccionar una ubicación"
              :interactive="true"
              @location-change="handleLocationChange"
            />
          </div>
        </div>

        <!-- GRID + PAGINACIÓN (componente separado) -->
        <SitesGrid
          :sites="sitesQuery"
          :page="currentPage"
          :totalPages="totalPages"
          :onNextPage="() => goToPage(currentPage + 1)"
          :onPrevPage="() => goToPage(currentPage - 1)"
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import { ChevronDown, ChevronUp } from 'lucide-vue-next'
import { useSitesFilters } from '@/composables/useSitesFilters'
import { useGetAllSitesQuery } from '@/api/sites/queries'

import SitesFilters from '@/components/sites/SitesFilters.vue'
import SitesGrid from '@/components/sites/SitesGrid.vue'
import SiteMap from '@/components/sites/SiteMap.vue'
import Text from '@/components/Text.vue'

// FILTROS
const filters = useSitesFilters()

// MAPA COLAPSABLE
const isMapExpanded = ref(false)
const selectedLat = ref(-34.6037)
const selectedLon = ref(-58.3816)

const handleLocationChange = (location: { lat: number; lon: number }) => {
  selectedLat.value = location.lat
  selectedLon.value = location.lon
  console.log('Nueva ubicación seleccionada:', location)
}

// PAGINACIÓN
const currentPage = ref(1)
const perPage = 24

// PARAMS PARA API: partimos de filters.apiParams y sobreescribimos page/per_page
const queryParamsWithPagination = computed(() => {
  return {
    ...filters.apiParams.value,   // ya trae name_or_description, orderBy, city, tags, etc.
    page: currentPage.value,
    per_page: perPage
  }
})


// QUERY: PASAMOS EL COMPUTED DIRECTAMENTE
const sitesQuery = useGetAllSitesQuery(queryParamsWithPagination)

watch(
  () => filters.appliedFilters.value,
  () => {
    currentPage.value = 1
  },
  { deep: true }
)

const totalItems = computed(() => (sitesQuery.data as any)?.value?.meta?.total ?? 0)
const perPageValue = computed(() => (sitesQuery.data as any)?.value?.meta?.per_page ?? perPage)
const totalPages = computed(() =>
  perPageValue.value > 0 ? Math.max(1, Math.ceil(totalItems.value / perPageValue.value)) : 1
)

function goToPage(page: number) {
  const p = Math.max(1, Math.min(page, totalPages.value))
  if (p === currentPage.value) return
  currentPage.value = p
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

</script>

