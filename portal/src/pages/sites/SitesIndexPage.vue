<template>
  <div class="w-full">
    <div class="flex justify-center w-full">
      <div class="flex flex-col items-center space-y-4 w-full max-w-6xl mt-4 px-4">
        
        <!-- FILTROS -->
        <SitesFilters />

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
  const base = (filters.apiParams?.value ?? {}) as Record<string, any>
  return {
    ...base,
    page: currentPage.value,
    per_page: perPage,               // <-- backend espera snake_case
    favorite: filters.appliedFilters.value.favorites ? true : undefined,
    order_by: filters.appliedFilters.value.orderBy ?? undefined,
    name_or_description: filters.appliedFilters.value.search ?? undefined,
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

