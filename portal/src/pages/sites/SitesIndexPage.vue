<template>
  <div class="w-full">
    <div class="flex justify-center w-full">
      <div
        class="flex flex-col items-center space-y-4 w-full max-w-6xl mt-4 px-4"
      >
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
import { computed, ref, watch } from 'vue'

import { useGetAllSitesQuery } from '@/api/sites/queries'
import SitesFilters from '@/components/sites/SitesFilters.vue'
import SitesGrid from '@/components/sites/SitesGrid.vue'
import { useSitesFilters } from '@/composables/useSitesFilters'

// FILTROS
const filters = useSitesFilters()

// PAGINACIÓN
const currentPage = ref(1)
const perPage = 24

// PARAMS PARA API: partimos de filters.apiParams y sobreescribimos page/per_page
const queryParamsWithPagination = computed(() => {
  return {
    ...filters.apiParams.value, // ya trae name_or_description, orderBy, city, tags, etc.
    page: currentPage.value,
    per_page: perPage,
  }
})

// QUERY: PASAMOS EL COMPUTED DIRECTAMENTE
const sitesQuery = useGetAllSitesQuery(queryParamsWithPagination)

watch(
  () => filters.appliedFilters.value,
  () => {
    currentPage.value = 1
  },
  { deep: true },
)

const totalItems = computed(() => sitesQuery.data?.value?.meta?.total ?? 0)
const perPageValue = computed(
  () => sitesQuery.data?.value?.meta?.per_page ?? perPage,
)
const totalPages = computed(() =>
  perPageValue.value > 0
    ? Math.max(1, Math.ceil(totalItems.value / perPageValue.value))
    : 1,
)

// Sitios para el mapa: solo los 24 sitios de la página actual (paginados)
const mapSites = computed(() => {
  const data = sitesQuery.data.value
  return data?.data || []
})

function goToPage(page: number) {
  const p = Math.max(1, Math.min(page, totalPages.value))
  if (p === currentPage.value) return
  currentPage.value = p
  window.scrollTo({ top: 0, behavior: 'smooth' })
}
</script>
