<template>
  <div class="w-full">
    <div class="flex justify-center w-full">
      <div class="flex flex-col items-center space-y-4 w-full max-w-6xl mt-4 px-4">

        <!-- FILTROS -->
        <SitesFilters :sites="mapSites" />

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
import { useSitesFilters } from '@/composables/useSitesFilters'
import { useGetAllSitesQuery } from '@/api/sites/queries'

import SitesFilters from '@/components/sites/SitesFilters.vue'
import SitesGrid from '@/components/sites/SitesGrid.vue'

// FILTROS
const filters = useSitesFilters()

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

// Query para obtener TODOS los sitios filtrados (sin paginación) para el mapa
// Solo se actualiza cuando cambian los filtros aplicados, no la paginación
const mapQueryParams = computed(() => {
  return {
    ...filters.apiParams.value,
    page: 1,
    per_page: 1000 // Obtener muchos sitios para el mapa
  }
})
const mapSitesQuery = useGetAllSitesQuery(mapQueryParams)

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

// Sitios para el mapa: todos los sitios filtrados (sin paginación)
const mapSites = computed(() => {
  const data = mapSitesQuery.data.value
  return data?.data || []
})

function goToPage(page: number) {
  const p = Math.max(1, Math.min(page, totalPages.value))
  if (p === currentPage.value) return
  currentPage.value = p
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

</script>

